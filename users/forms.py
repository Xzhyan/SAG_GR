from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm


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


class RegisterForm(UserCreationForm):
    username = forms.CharField(
        label="Usuário",
        widget=forms.TelInput(
            attrs={
                'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                'placeholder': "digite o nome de usuário"
            }
        )
    )

    password1 = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                'placeholder': "digite e senha de acesso"
            }
        )
    )

    password2 = forms.CharField(
        label="Confirme a senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                'placeholder': "digite a mesma senha"
            }
        )
    )
