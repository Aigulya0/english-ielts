from django import forms
from .models import IELTSProgress

class IELTSProgressForm(forms.ModelForm):
    class Meta:
        model = IELTSProgress
        fields = ['student', 'listening', 'reading', 'writing', 'speaking']
