from django.urls import path
from . import views

urlpatterns = [
    path('', views.nutrition_home, name='nutrition_home'),
    path('mealplans/', views.mealplan_list, name='mealplan_list'),
    path('mealplans/create/', views.mealplan_create, name='mealplan_create'),
    path('nutritiontips/', views.nutritiontip_list, name='nutritiontip_list'),
    path('nutritiontips/create/', views.nutritiontip_create, name='nutritiontip_create'),
    # API endpoints
    path('api/mealplans/', views.api_mealplans, name='api_mealplans'),
    path('api/mealplans/create/', views.api_create_mealplan, name='api_create_mealplan'),
    path('api/nutritiontips/', views.api_nutritiontips, name='api_nutritiontips'),
    path('api/nutritiontips/create/', views.api_create_nutritiontip, name='api_create_nutritiontip'),
]
