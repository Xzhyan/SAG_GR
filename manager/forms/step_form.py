from django import forms
from ..models import ProcessStep


class StepForm(forms.ModelForm):
    """Form de etapa do processo"""

    class Meta:
        model = ProcessStep
        fields = [
            'description',
            'department_involved',
            'external_department',
        ]

        labels = {
            'description': "Descrição da etapa",
            'department_involved': "Seção/Departamento envolvido",
            'external_department': "Organização externa envolvida"
        }

        widgets = {
            'description': forms.Textarea(
                attrs={
                    'class': "col-span-3 w-full text-md font-normal h-15 bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "descreva como essa etapa é feita... ex: o documento tal é enviado para tal lugar..."
                }
            ),

            'department_involved': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal h-15 bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'external_department': forms.TextInput(
                attrs={
                    'class': "w-full text-md font-normal h-15 bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "nome de organização ou OM externa envolvida"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['department_involved'].empty_label = "selecione uma seção/departamento envolvido"