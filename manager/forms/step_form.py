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
                    'class': "w-full h-28 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descreva como essa etapa é feita... ex: o documento tal é enviado para tal lugar..."
                }
            ),

            'department_involved': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'external_department': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome de organização ou OM externa envolvida"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['department_involved'].empty_label = "selecione uma seção/departamento envolvido"



class UpdateStepForm(forms.ModelForm):
    """Form de etapa do processo"""

    class Meta:
        model = ProcessStep
        fields = [
            'order',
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
            'order': forms.NumberInput(
                attrs={
                    'class': "w-8"
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full h-28 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descreva como essa etapa é feita... ex: o documento tal é enviado para tal lugar..."
                }
            ),

            'department_involved': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'external_department': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome de organização ou OM externa envolvida"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['order'].disabled = True

        self.fields['department_involved'].empty_label = "selecione uma seção/departamento envolvido"
