from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from django.contrib.auth import login, logout, update_session_auth_hash, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# manager models
from manager.models import Department
User = get_user_model()

# forms
from .forms import LoginForm, RegisterForm, NewPasswordChangeForm, AccessRequestForm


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

            return redirect('home')

        else:
            messages.error(request, "Acesso ao sistema negado!")

    else:
        form = LoginForm()

    context = {
        'form': form
    }

    return render(request, 'users/login.html', context)


def user_register(request: HttpRequest) -> HttpResponse:
    """Tela de registro no sistema"""

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            messages.success(request, "Usuário registrado com sucesso!")
            return redirect('user-login')

        else:
            messages.error(request, "Erro ao registrar usuário!")

    else:
        form = RegisterForm()

    context = {
        'form': form,
    }

    return render(request, 'users/register.html', context)


def user_logout(request: HttpRequest) -> HttpResponse:
    """Faz o logout do usuário"""

    logout(request)

    return redirect('user-login')


@login_required
def profile(request: HttpRequest) -> HttpResponse:
    """Tela do perfil do usuário"""

    if request.method == 'POST':
        form_name = request.POST.get('form_name')

        if form_name == 'department':
            form = AccessRequestForm(request.POST)

            if form.is_valid():
                access = form.save(commit=False)
                access.user = request.user
                access.save()

                messages.success(request, "Solicitação enviada! Aguarde a autorização...")
                return redirect('profile')

            else:
                messages.error(request, "Erro ao enviar a solicitação!")

        if form_name == 'changepass':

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
    
    form_access = AccessRequestForm()

    # Seção do usuário logado
    department = Department.objects.filter(manager=request.user).first()

    context = {
        'form': form,
        'form_access': form_access,
        'user': request.user,
        'department': department
    }

    return render(request, 'users/profile.html', context)


@login_required
def guide(request: HttpRequest) -> HttpResponse:
    """Tela de guia e tutorias do uso do sistema"""

    return render(request, 'users/guide.html')
