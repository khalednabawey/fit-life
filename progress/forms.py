from django import forms
from .models import ProgressEntry

class ProgressEntryForm(forms.ModelForm):
    class Meta:
        model = ProgressEntry
        fields = ['weight_kg', 'body_fat_percent', 'notes']
