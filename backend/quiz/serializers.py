from rest_framework import serializers
from .models import User, Sector, Quiz, Question, Choice, Attempt


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'google_sub', 'display_name', 'email', 'photo_url', 'total_points']


class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'question_id', 'text', 'is_correct']


class QuestionSerializer(serializers.ModelSerializer):
    choices = ChoiceSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'quiz_id', 'text', 'type', 'order', 'choices']


class QuizSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = ['id', 'sector_id', 'title', 'time_limit_seconds', 'questions']


class SectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sector
        fields = ['id', 'name', 'description', 'slug', 'order', 'image_url']


class AttemptAnswerSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    choice_ids = serializers.ListField(child=serializers.IntegerField())


class AttemptCreateSerializer(serializers.Serializer):
    quiz_id = serializers.IntegerField()
    sector_id = serializers.IntegerField()
    started_at = serializers.DateTimeField()
    finished_at = serializers.DateTimeField()
    elapsed_seconds = serializers.IntegerField()
    answers = AttemptAnswerSerializer(many=True)


class AttemptResponseSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    score = serializers.IntegerField()
    user_total_points = serializers.IntegerField()


class LeaderboardEntrySerializer(serializers.ModelSerializer):
    user = UserSerializer()
    rank = serializers.IntegerField()
    sectors_completed = serializers.IntegerField(required=False)

    class Meta:
        model = Attempt
        fields = ['rank', 'user', 'score', 'sectors_completed']


class GoogleTokenSerializer(serializers.Serializer):
    id_token = serializers.CharField()


class AuthResponseSerializer(serializers.Serializer):
    access_token = serializers.CharField()
    refresh_token = serializers.CharField()
    user = UserSerializer()