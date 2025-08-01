from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import MealPlan, NutritionTip
from .forms import MealPlanForm, NutritionTipForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

@login_required
def nutrition_home(request):
    """Nutrition landing page with links to meal plans and tips."""
    return render(request, 'nutrition/nutrition_home.html')

@login_required
def mealplan_list(request):
    mealplans = MealPlan.objects.filter(user=request.user)
    return render(request, 'nutrition/mealplan_list.html', {'mealplans': mealplans})

@login_required
def mealplan_create(request):
    if request.method == 'POST':
        form = MealPlanForm(request.POST)
        if form.is_valid():
            mealplan = form.save(commit=False)
            mealplan.user = request.user
            mealplan.save()
            return redirect('mealplan_list')
    else:
        form = MealPlanForm()
    return render(request, 'nutrition/mealplan_form.html', {'form': form})

@login_required
def nutritiontip_list(request):
    tips = NutritionTip.objects.all().order_by('-created_at')
    return render(request, 'nutrition/nutritiontip_list.html', {'tips': tips})

@login_required
def nutritiontip_create(request):
    if request.method == 'POST':
        form = NutritionTipForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('nutritiontip_list')
    else:
        form = NutritionTipForm()
    return render(request, 'nutrition/nutritiontip_form.html', {'form': form})

# API endpoints
@login_required
@require_http_methods(["GET"])
def api_mealplans(request):
    mealplans = MealPlan.objects.filter(user=request.user)
    data = [
        {
            'id': m.id,
            'name': m.name,
            'description': m.description,
            'date': m.date,
        } for m in mealplans
    ]
    return JsonResponse({'mealplans': data})

@login_required
@csrf_exempt
@require_http_methods(["POST"])
def api_create_mealplan(request):
    data = json.loads(request.body)
    mealplan = MealPlan.objects.create(
        user=request.user,
        name=data.get('name'),
        description=data.get('description', '')
    )
    return JsonResponse({'id': mealplan.id, 'name': mealplan.name, 'description': mealplan.description, 'date': mealplan.date})

@login_required
@require_http_methods(["GET"])
def api_nutritiontips(request):
    tips = NutritionTip.objects.all().order_by('-created_at')
    data = [
        {
            'id': t.id,
            'title': t.title,
            'content': t.content,
            'created_at': t.created_at,
        } for t in tips
    ]
    return JsonResponse({'nutritiontips': data})

@login_required
@csrf_exempt
@require_http_methods(["POST"])
def api_create_nutritiontip(request):
    data = json.loads(request.body)
    tip = NutritionTip.objects.create(
        title=data.get('title'),
        content=data.get('content', '')
    )
    return JsonResponse({'id': tip.id, 'title': tip.title, 'content': tip.content, 'created_at': tip.created_at})
