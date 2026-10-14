from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, PasswordChangeForm

User = get_user_model() # CustomUser model

# models
from .models import AccessRequest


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
    class Meta:
        model = User
        fields = ('username',)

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
                'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-400 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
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


class AccessRequestForm(forms.ModelForm):
    """Form da requisição de acesso"""

    class Meta:
        model = AccessRequest
        fields = ['department']

        labels = {'department': "Seção"}

        widgets = {
            'department': forms.Select(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['department'].empty_label = "selecione a sua seção"


class ChangeUserForm(forms.ModelForm):
    """Form para atualizar o usuário"""

    class Meta:
        model = User
        fields = ['role', 'groups']

        labels = {
            'role': "Nível de acesso",
            'groups': "Grupo de permissões"
        }

        widgets = {
            'role': forms.Select(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none ",
                }
            ),

            'groups': forms.SelectMultiple(
                attrs={
                    'class': (
                        'w-full font-normal bg-gray-200 hover:bg-gray-100'
                        'transition p-2 rounded-md shadow-md border border-gray-400 '
                        'outline-none [&>option]:p-2 [&>option:checked]:bg-gray-400'
                    ),
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['role'].empty_label = "selecione o nível de acesso"
