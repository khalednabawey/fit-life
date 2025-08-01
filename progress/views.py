from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import ProgressEntry
from .forms import ProgressEntryForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

@login_required
def progress_list(request):
    entries = ProgressEntry.objects.filter(user=request.user).order_by('-date')
    return render(request, 'progress/progress_list.html', {'entries': entries})

@login_required
def progress_create(request):
    if request.method == 'POST':
        form = ProgressEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('progress_list')
    else:
        form = ProgressEntryForm()
    return render(request, 'progress/progress_form.html', {'form': form})

# API endpoints
@login_required
@require_http_methods(["GET"])
def api_progress_entries(request):
    entries = ProgressEntry.objects.filter(user=request.user).order_by('-date')
    data = [
        {
            'id': e.id,
            'date': e.date,
            'weight_kg': e.weight_kg,
            'body_fat_percent': e.body_fat_percent,
            'notes': e.notes,
        } for e in entries
    ]
    return JsonResponse({'progress_entries': data})

@login_required
@csrf_exempt
@require_http_methods(["POST"])
def api_create_progress_entry(request):
    data = json.loads(request.body)
    entry = ProgressEntry.objects.create(
        user=request.user,
        weight_kg=data.get('weight_kg'),
        body_fat_percent=data.get('body_fat_percent'),
        notes=data.get('notes', '')
    )
    return JsonResponse({'id': entry.id, 'date': entry.date, 'weight_kg': entry.weight_kg, 'body_fat_percent': entry.body_fat_percent, 'notes': entry.notes})
