from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Workout, Exercise
from .forms import WorkoutForm, ExerciseForm
from django.http import JsonResponse

@login_required
def workout_list(request):
    workouts = Workout.objects.filter(user=request.user)
    return render(request, 'workouts/workout_list.html', {'workouts': workouts})

@login_required
def workout_detail(request, pk):
    workout = get_object_or_404(Workout, pk=pk, user=request.user)
    exercises = workout.exercises.all()
    return render(request, 'workouts/workout_detail.html', {'workout': workout, 'exercises': exercises})

@login_required
def workout_create(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            return redirect('workout_detail', pk=workout.pk)
    else:
        form = WorkoutForm()
    return render(request, 'workouts/workout_form.html', {'form': form})

@login_required
def exercise_add(request, workout_pk):
    workout = get_object_or_404(Workout, pk=workout_pk, user=request.user)
    if request.method == 'POST':
        form = ExerciseForm(request.POST)
        if form.is_valid():
            exercise = form.save(commit=False)
            exercise.workout = workout
            exercise.save()
            return redirect('workout_detail', pk=workout.pk)
    else:
        form = ExerciseForm()
    return render(request, 'workouts/exercise_form.html', {'form': form, 'workout': workout})

# Simple API endpoints
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

@login_required
@require_http_methods(["GET"])
def api_workouts(request):
    workouts = Workout.objects.filter(user=request.user)
    data = [
        {
            'id': w.id,
            'name': w.name,
            'description': w.description,
            'date': w.date,
            'exercises': [
                {
                    'id': e.id,
                    'name': e.name,
                    'sets': e.sets,
                    'reps': e.reps,
                    'weight_kg': e.weight_kg,
                } for e in w.exercises.all()
            ]
        } for w in workouts
    ]
    return JsonResponse({'workouts': data})

@login_required
@csrf_exempt
@require_http_methods(["POST"])
def api_create_workout(request):
    data = json.loads(request.body)
    workout = Workout.objects.create(
        user=request.user,
        name=data.get('name'),
        description=data.get('description', '')
    )
    return JsonResponse({'id': workout.id, 'name': workout.name, 'description': workout.description, 'date': workout.date})
