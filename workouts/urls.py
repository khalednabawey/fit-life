from django.urls import path
from . import views

urlpatterns = [
    path('', views.workout_list, name='workout_list'),
    path('workout/<int:pk>/', views.workout_detail, name='workout_detail'),
    path('workout/create/', views.workout_create, name='workout_create'),
    path('workout/<int:workout_pk>/exercise/add/', views.exercise_add, name='exercise_add'),
    # API endpoints
    path('api/workouts/', views.api_workouts, name='api_workouts'),
    path('api/workouts/create/', views.api_create_workout, name='api_create_workout'),
]
