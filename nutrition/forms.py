from django import forms
from .models import MealPlan, NutritionTip

class MealPlanForm(forms.ModelForm):
    class Meta:
        model = MealPlan
        fields = ['name', 'description']

class NutritionTipForm(forms.ModelForm):
    class Meta:
        model = NutritionTip
        fields = ['title', 'content']
