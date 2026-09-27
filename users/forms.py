from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, PasswordChangeForm


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Usuário",
        widget=forms.TelInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "digite o nome de usuário"
            }
        )
    )

    password = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "digite e senha de acesso"
            }
        )
    )


class RegisterForm(UserCreationForm):
    username = forms.CharField(
        label="Usuário",
        widget=forms.TelInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "digite o nome de usuário"
            }
        )
    )

    password1 = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "digite e senha de acesso"
            }
        )
    )

    password2 = forms.CharField(
        label="Confirme a senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "digite a mesma senha"
            }
        )
    )


class NewPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(
        label="Senha antiga",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "digite e senha de acesso antiga"
            }
        )
    )

    new_password1 = forms.CharField(
        label="Nova senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "digite e nova senha de acesso"
            }
        )
    )

    new_password2 = forms.CharField(
        label="Confirme a nova senha",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                'placeholder': "repita a nova senha de acesso"
            }
        )
    )