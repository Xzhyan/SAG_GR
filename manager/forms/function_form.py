from django import forms
from ..models import Function


class FunctionForm(forms.ModelForm):
    """Form para adicionar função"""

    class Meta:
        model = Function
        fields = [
            'name',
            'description'
        ]

        labels = {
            'name': "Nome",
            'descripton': "Descrição"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome da função..."
                }
            ),
            'description': forms.Textarea(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descrição da função..."
                }
            )
        }
