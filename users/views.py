from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# manager models
from manager.models import Department

# forms
from .forms import LoginForm, RegisterForm, NewPasswordChangeForm


def home(request: HttpRequest) -> HttpResponse:
    """Tela inicial"""

    return render(request, 'users/home.html')


def user_login(request: HttpRequest) -> HttpResponse:
    """Tela de acesso ao sistema"""

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(request, "Acesso ao sistema autorizado!")

            if user.role == 'auditor':
                return redirect('general-vision')

            return redirect('department')

        else:
            messages.error(request, "Acesso ao sistema negado!")

    else:
        form = LoginForm()

    context = {
        'form': form
    }

    return render(request, 'users/login.html', context)


def user_logout(request: HttpRequest) -> HttpResponse:
    """Faz o logout do usuário"""

    logout(request)

    return redirect('user-login')


@login_required
def profile(request: HttpRequest) -> HttpResponse:
    """Tela do perfil do usuário"""

    if request.method == 'POST':
        form = NewPasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()

            update_session_auth_hash(request, user)

            messages.success(request, "Senha alterada com sucesso!")
            return redirect('profile')

        else:
            messages.error(request, "Erro ao alterar a senha!")

    else:
        form = NewPasswordChangeForm(request.user)

    if request.user.role != 'auditor':
        department = get_object_or_404(Department, manager=request.user)

    else:
        department = {'name': "sem seção"}

    context = {
        'form': form,
        'user': request.user,
        'department': department
    }

    return render(request, 'users/profile.html', context)
