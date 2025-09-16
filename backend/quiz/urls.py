from django.urls import path
from . import views

urlpatterns = [
    path('auth/google/', views.google_login, name='google_login'),
    path('sectors/', views.sectors_list, name='sectors_list'),
    path('sectors/<int:sector_id>/quiz/', views.sector_quiz, name='sector_quiz'),
    path('attempts/', views.submit_attempt, name='submit_attempt'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('me/', views.profile, name='profile'),
]