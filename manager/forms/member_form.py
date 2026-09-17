from django import forms
from ..models import Member


class MemberForm(forms.ModelForm):
    """Form para adicionar Membro"""

    class Meta:
        model = Member
        fields = [
            'role',
            'name',
            'function'
        ]

        labels = {
            'role': "Graduação/Cargo",
            'name': "Nome",
            'function': "Função"
        }

        widgets = {
            'role': forms.Select(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'name': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome do membro"
                }
            ),

            'function': forms.Select(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            )
        }

        error_messages = {
            'name': {
                'unique': 'Já existe um membro com esse nome.'
            }
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['role'].empty_label = "selecione uma graduação/cargo"
        self.fields['function'].empty_label = "selecione uma função"
