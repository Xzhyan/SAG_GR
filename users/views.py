from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from django.contrib.auth import login, logout
from django.contrib import messages

# forms
from .forms import LoginForm, RegisterForm


def user_login(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())

            messages.success(request, "Acesso ao sistema autorizado!")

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


# def user_register(request: HttpRequest) -> HttpResponse:
#     """Tela de registro de usuário"""

#     if request.method == 'POST':
#         form = RegisterForm(request, data=request.POST)

#     else:
#         form = RegisterForm()

#     context = {
#         'form': form,
#     }

#     return render(request, 'users/register.html', context)
    
