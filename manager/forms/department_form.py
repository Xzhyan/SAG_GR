from django import forms
from ..models import Department


class DepartmentForm(forms.ModelForm):
    """Form do Departamento"""

    class Meta:
        model = Department
        fields = [
            'name',
            'description'
        ]

        labels = {
            'name': "Nome",
            'description': "Descrição"
        }

        widgets = {
            'name': forms.TelInput(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "nome da seção/departamento"
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full h-30 text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "descrição da seção/departamento"
                }
            )
        }
