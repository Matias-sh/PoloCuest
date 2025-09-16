from django.db import models
from django.contrib.auth.models import AbstractUser
import json


class User(AbstractUser):
    google_sub = models.CharField(max_length=255, unique=True)
    display_name = models.CharField(max_length=255, blank=True, null=True)
    photo_url = models.URLField(blank=True, null=True)
    total_points = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.display_name or self.username} ({self.email})"


class Sector(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    slug = models.SlugField(max_length=100, unique=True)
    order = models.IntegerField(default=0)
    image_url = models.URLField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Quiz(models.Model):
    sector = models.ForeignKey(Sector, on_delete=models.CASCADE, related_name='quizzes')
    title = models.CharField(max_length=255)
    time_limit_seconds = models.IntegerField(default=300)  # 5 minutes by default
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.sector.name}"


class Question(models.Model):
    QUESTION_TYPES = [
        ('single', 'Single Choice'),
        ('multiple', 'Multiple Choice'),
    ]

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    type = models.CharField(max_length=10, choices=QUESTION_TYPES, default='single')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Q{self.order}: {self.text[:50]}"


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.text} ({'✓' if self.is_correct else '✗'})"


class Attempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    sector = models.ForeignKey(Sector, on_delete=models.CASCADE, related_name='attempts')
    started_at = models.DateTimeField()
    finished_at = models.DateTimeField(blank=True, null=True)
    elapsed_seconds = models.IntegerField(blank=True, null=True)
    score = models.IntegerField(blank=True, null=True)
    answers_json = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['user', 'sector']  # One attempt per user per sector

    def __str__(self):
        return f"{self.user.display_name} - {self.sector.name} - {self.score}pts"

    @property
    def answers(self):
        if self.answers_json:
            return json.loads(self.answers_json) if isinstance(self.answers_json, str) else self.answers_json
        return []

    def calculate_score(self):
        if not self.answers or not self.elapsed_seconds:
            return 0

        correct_answers = 0
        total_questions = self.quiz.questions.count()

        for answer in self.answers:
            question_id = answer.get('question_id')
            choice_ids = answer.get('choice_ids', [])

            try:
                question = self.quiz.questions.get(id=question_id)
                correct_choices = list(question.choices.filter(is_correct=True).values_list('id', flat=True))

                if sorted(choice_ids) == sorted(correct_choices):
                    correct_answers += 1
            except Question.DoesNotExist:
                continue

        # Base score: 100 points per correct answer
        base_score = correct_answers * 100

        # Time bonus calculation
        time_ratio = self.elapsed_seconds / self.quiz.time_limit_seconds
        if time_ratio <= 0.3:
            time_bonus = 50  # Very fast
        elif time_ratio <= 0.5:
            time_bonus = 30  # Fast
        elif time_ratio <= 0.7:
            time_bonus = 20  # Moderate
        elif time_ratio <= 0.9:
            time_bonus = 10  # A bit slow
        elif time_ratio <= 1.0:
            time_bonus = 5   # Slow but within limit
        else:
            time_bonus = 0   # Over time limit

        return base_score + time_bonus