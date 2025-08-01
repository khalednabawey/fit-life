from django.urls import path
from . import views

urlpatterns = [
    path('', views.progress_list, name='progress_list'),
    path('create/', views.progress_create, name='progress_create'),
    # API endpoints
    path('api/', views.api_progress_entries, name='api_progress_entries'),
    path('api/create/', views.api_create_progress_entry, name='api_create_progress_entry'),
]
