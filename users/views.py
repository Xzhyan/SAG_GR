from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm


def user_login(request):
    form = AuthenticationForm()

    context = {
        'form': form
    }

    return render(request, 'users/login.html', context)