from django import forms
from ..models import MemberRole


class MemberRoleForm(forms.ModelForm):
    """Form para adicionar cargo/graduação"""

    class Meta:
        model = MemberRole
        fields = [
            'name'
        ]

        labels = {
            'name': "Nome"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome do cargo..."
                }
            )
        }
