from django import forms
from .models import (
    Process
)

class ProcessFrom(forms.ModelForm):
    """Form para adicionar Processo"""

    class Meta:
        model = Process
        fields = [
            'name',
            'department',
            'description',
            'owner'
        ]

        labels = {
            'name': "Nome",
            'department': "Seção/Departamento",
            'description': "Descrição",
            'owner': "Gestor"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': ""
                }
            ),

            'department': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full text-md font-normal h-40 bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'owner': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['department'].empty_label = "selecione um departamento"
        self.fields['owner'].empty_label = "selecione um gestor"

