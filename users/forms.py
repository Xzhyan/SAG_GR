from django import forms
from django.contrib.auth.forms import AuthenticationForm


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Usuário",
        widget=forms.TelInput(
            attrs={
                'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                'placeholder': "digite o nome de usuário"
            }
        )
    )

    password = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                'placeholder': "digite e senha de acesso"
            }
        )
    )
