from django import forms
from ..models import Organization


class OrganizationForm(forms.ModelForm):
    """From do modelo Organization"""

    class Meta:
        model = Organization
        fields = [
            'name',
            'acronym',
            'code',
            'linked',
            'cnpj',
            'email',
            'phone',
            'address',
            'city',
            'state'
        ]

        labels = {
            'name': "Nome",
            'acronym': "Sigla",
            'code': "Código",
            'linked': "Vínculo",
            'cnpj': "CNPJ",
            'email': "E-mail",
            'phone': "Contato",
            'address': "Endereço",
            'city': "Cidade",
            'state': "Estado"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Nome da organização"
                }
            ),

            'acronym': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Sigla"
                }
            ),

            'code': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Código"
                }
            ),

            'linked': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Vínculo"
                }
            ),

            'cnpj': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "CNPJ da organização"
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "E-mail da organização"
                }
            ),

            'phone': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Número de contato"
                }
            ),

            'address': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Endereço, logradouro e número"
                }
            ),

            'city': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Cidade"
                }
            ),

            'state': forms.Select(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),
        }

