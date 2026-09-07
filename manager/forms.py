from django import forms
from .models import (
    Process
)

class ProcessFrom(forms.ModelForm):
    """Form para adicionar Processo"""

    class Meta:
        model = Process
        fiels = [
            'name',
            'department',
            'description'
            'owner'
        ]

