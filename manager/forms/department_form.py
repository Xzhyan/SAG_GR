from django import forms
from ..models import Department


class DepartmentForm(forms.ModelForm):
    """Form do Departamento"""

    class Meta:
        model = Department
        fields = [
            'name',
            'description',
            # 'manager'
        ]

        labels = {
            'name': "Nome",
            'description': "Descrição",
            # 'manager': "Gestor"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome da seção/departamento"
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full font-normal h-[80px] bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descrição da seção/departamento"
                }
            ),

            # 'manager': forms.Select(
            #     attrs={
            #         'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
            #     }
            # )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # self.fields['manager'].empty_label = "sem gestor"
