from django.db.models import Count, Max, F
from django.utils import timezone
from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiResponse
from .models import User, Sector, Quiz, Question, Choice, Attempt
from .serializers import (
    UserSerializer, SectorSerializer, QuizSerializer,
    AttemptCreateSerializer, AttemptResponseSerializer,
    LeaderboardEntrySerializer, GoogleTokenSerializer, AuthResponseSerializer
)
from .utils import verify_google_token, generate_jwt_tokens
import json


@extend_schema(
    request=GoogleTokenSerializer,
    responses={
        200: OpenApiResponse(response=AuthResponseSerializer, description="Login successful"),
        400: OpenApiResponse(description="Invalid token"),
    },
    tags=['Authentication']
)
@api_view(['POST'])
@permission_classes([AllowAny])
def google_login(request):
    """Login with Google ID token."""
    serializer = GoogleTokenSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    try:
        google_user_info = verify_google_token(serializer.validated_data['id_token'])

        # Get or create user
        user, created = User.objects.get_or_create(
            google_sub=google_user_info['google_sub'],
            defaults={
                'username': google_user_info['email'],
                'email': google_user_info['email'],
                'display_name': google_user_info['display_name'],
                'photo_url': google_user_info['photo_url'],
            }
        )

        # Update user info if not created
        if not created:
            user.display_name = google_user_info['display_name']
            user.photo_url = google_user_info['photo_url']
            user.save()

        # Generate JWT tokens
        access_token, refresh_token = generate_jwt_tokens(user)

        return Response({
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': UserSerializer(user).data
        })

    except ValueError as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    responses={200: SectorSerializer(many=True)},
    tags=['Sectors']
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sectors_list(request):
    """Get list of all active sectors."""
    sectors = Sector.objects.filter(is_active=True)
    serializer = SectorSerializer(sectors, many=True)
    return Response(serializer.data)


@extend_schema(
    responses={200: QuizSerializer},
    tags=['Quizzes']
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sector_quiz(request, sector_id):
    """Get quiz for a specific sector."""
    try:
        sector = Sector.objects.get(id=sector_id, is_active=True)
        quiz = Quiz.objects.filter(sector=sector, is_active=True).first()

        if not quiz:
            return Response({'error': 'No quiz found for this sector'},
                          status=status.HTTP_404_NOT_FOUND)

        serializer = QuizSerializer(quiz)
        return Response(serializer.data)

    except Sector.DoesNotExist:
        return Response({'error': 'Sector not found'}, status=status.HTTP_404_NOT_FOUND)


@extend_schema(
    request=AttemptCreateSerializer,
    responses={
        201: AttemptResponseSerializer,
        400: OpenApiResponse(description="Invalid data"),
    },
    tags=['Attempts']
)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_attempt(request):
    """Submit a quiz attempt."""
    serializer = AttemptCreateSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    data = serializer.validated_data

    try:
        quiz = Quiz.objects.get(id=data['quiz_id'], is_active=True)
        sector = Sector.objects.get(id=data['sector_id'], is_active=True)

        # Check if user already has an attempt for this sector
        existing_attempt = Attempt.objects.filter(
            user=request.user,
            sector=sector
        ).first()

        if existing_attempt:
            # Update only if new score is better
            new_score = calculate_attempt_score(quiz, data['answers'], data['elapsed_seconds'])
            if new_score <= existing_attempt.score:
                return Response(
                    AttemptResponseSerializer({
                        'id': existing_attempt.id,
                        'score': existing_attempt.score,
                        'user_total_points': request.user.total_points
                    }).data
                )
            else:
                # Update existing attempt
                existing_attempt.started_at = data['started_at']
                existing_attempt.finished_at = data['finished_at']
                existing_attempt.elapsed_seconds = data['elapsed_seconds']
                existing_attempt.score = new_score
                existing_attempt.answers_json = data['answers']
                existing_attempt.save()

                # Update user's total points
                update_user_total_points(request.user)

                return Response(
                    AttemptResponseSerializer({
                        'id': existing_attempt.id,
                        'score': new_score,
                        'user_total_points': request.user.total_points
                    }).data,
                    status=status.HTTP_201_CREATED
                )

        # Create new attempt
        score = calculate_attempt_score(quiz, data['answers'], data['elapsed_seconds'])

        attempt = Attempt.objects.create(
            user=request.user,
            quiz=quiz,
            sector=sector,
            started_at=data['started_at'],
            finished_at=data['finished_at'],
            elapsed_seconds=data['elapsed_seconds'],
            score=score,
            answers_json=data['answers']
        )

        # Update user's total points
        update_user_total_points(request.user)

        return Response(
            AttemptResponseSerializer({
                'id': attempt.id,
                'score': score,
                'user_total_points': request.user.total_points
            }).data,
            status=status.HTTP_201_CREATED
        )

    except (Quiz.DoesNotExist, Sector.DoesNotExist):
        return Response({'error': 'Quiz or Sector not found'},
                       status=status.HTTP_404_NOT_FOUND)


@extend_schema(
    parameters=[
        {
            'name': 'scope',
            'in': 'query',
            'required': True,
            'schema': {'type': 'string', 'enum': ['global', 'sector']}
        },
        {
            'name': 'id',
            'in': 'query',
            'required': False,
            'schema': {'type': 'integer'}
        }
    ],
    responses={200: LeaderboardEntrySerializer(many=True)},
    tags=['Leaderboard']
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def leaderboard(request):
    """Get leaderboard - global or by sector."""
    scope = request.query_params.get('scope', 'global')
    sector_id = request.query_params.get('id')

    if scope == 'sector' and sector_id:
        # Sector leaderboard
        attempts = Attempt.objects.filter(
            sector_id=sector_id
        ).select_related('user').order_by('-score')[:50]

        entries = []
        for rank, attempt in enumerate(attempts, 1):
            entries.append({
                'rank': rank,
                'user': UserSerializer(attempt.user).data,
                'score': attempt.score,
            })

    else:
        # Global leaderboard
        users = User.objects.annotate(
            sectors_completed=Count('attempts', distinct=True)
        ).filter(total_points__gt=0).order_by('-total_points')[:50]

        entries = []
        for rank, user in enumerate(users, 1):
            entries.append({
                'rank': rank,
                'user': UserSerializer(user).data,
                'score': user.total_points,
                'sectors_completed': user.sectors_completed,
            })

    return Response({
        'scope': scope,
        'sector_id': int(sector_id) if sector_id else None,
        'entries': entries
    })


@extend_schema(
    responses={200: UserSerializer},
    tags=['Profile']
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    """Get current user profile."""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


def calculate_attempt_score(quiz, answers, elapsed_seconds):
    """Calculate score for an attempt."""
    correct_answers = 0

    for answer in answers:
        question_id = answer.get('question_id')
        choice_ids = answer.get('choice_ids', [])

        try:
            question = quiz.questions.get(id=question_id)
            correct_choices = list(question.choices.filter(is_correct=True).values_list('id', flat=True))

            if sorted(choice_ids) == sorted(correct_choices):
                correct_answers += 1
        except Question.DoesNotExist:
            continue

    # Base score: 100 points per correct answer
    base_score = correct_answers * 100

    # Time bonus
    time_ratio = elapsed_seconds / quiz.time_limit_seconds
    if time_ratio <= 0.3:
        time_bonus = 50
    elif time_ratio <= 0.5:
        time_bonus = 30
    elif time_ratio <= 0.7:
        time_bonus = 20
    elif time_ratio <= 0.9:
        time_bonus = 10
    elif time_ratio <= 1.0:
        time_bonus = 5
    else:
        time_bonus = 0

    return base_score + time_bonus


def update_user_total_points(user):
    """Update user's total points based on their best attempts."""
    total_points = Attempt.objects.filter(user=user).aggregate(
        total=models.Sum('score')
    )['total'] or 0

    user.total_points = total_points
    user.save()