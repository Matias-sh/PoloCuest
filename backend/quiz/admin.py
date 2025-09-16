from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Sector, Quiz, Question, Choice, Attempt


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'display_name', 'total_points', 'created_at')
    list_filter = ('is_staff', 'is_superuser', 'created_at')
    search_fields = ('username', 'email', 'display_name', 'google_sub')
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = BaseUserAdmin.fieldsets + (
        ('Google Info', {
            'fields': ('google_sub', 'display_name', 'photo_url')
        }),
        ('Game Stats', {
            'fields': ('total_points',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4
    ordering = ['order']


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1
    inlines = [ChoiceInline]
    ordering = ['order']


@admin.register(Sector)
class SectorAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order', 'name']


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'sector', 'time_limit_seconds', 'is_active', 'created_at')
    list_filter = ('sector', 'is_active', 'created_at')
    search_fields = ('title', 'sector__name')
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'quiz', 'type', 'order')
    list_filter = ('type', 'quiz__sector')
    search_fields = ('text', 'quiz__title')
    inlines = [ChoiceInline]
    ordering = ['quiz', 'order']


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ('text', 'question', 'is_correct', 'order')
    list_filter = ('is_correct', 'question__quiz__sector')
    search_fields = ('text', 'question__text')


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'sector', 'score', 'elapsed_seconds', 'created_at')
    list_filter = ('sector', 'created_at')
    search_fields = ('user__display_name', 'user__email', 'sector__name')
    readonly_fields = ('created_at',)
    ordering = ['-created_at']

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'sector', 'quiz')