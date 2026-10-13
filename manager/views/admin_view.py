from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.db import transaction


# model de usuario
from django.contrib.auth import get_user_model
User = get_user_model()

# models
from ..models import Organization, Department
from users.models import AccessRequest

# forms
from ..forms.department_form import DepartmentForm


@login_required
def admin_page(request: HttpRequest) -> HttpResponse:
    """Tela do adminitrador"""

    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            department = form
            department.save()

            messages.success(request, "Nova seção adicionada com sucesso!")
            return redirect('admin-page')

        else:
            messages.error(request, "Erro ao adicionar a seção!")

    else:
        form = DepartmentForm()

    departments = Department.objects.all()

    access_requests = AccessRequest.objects.filter(is_active=True)
   
    context = {
        'departments': departments,
        'access_requests': access_requests,
        'form': form,
    }

    return render(request, 'admin/admin_page.html', context)


def access_authorize(request: HttpRequest, id: int) -> HttpResponse:
    """Autoriza o acesso"""

    access_request = get_object_or_404(AccessRequest, id=id, is_active=True)

    with transaction.atomic():
        department = access_request.department

        # O primeiro processo é definir o usuário solicitante como gestor da seção solicitada
        department.manager = access_request.user
        department.save(update_fields=['manager'])

        # Dps a solicitação tem seu estado desativado
        access_request.is_active = False
        access_request.save(update_fields=['is_active'])

    messages.success(request, f"O usuário {access_request.user} foi autorizado!")
    return redirect('admin-page')


def access_deny(request: HttpRequest, id: int) -> HttpResponse:
    """Nega o acesso"""

    access_request = get_object_or_404(AccessRequest, id=id, is_active=True)

    # Ao negar o acesso, o estado da solicitação é alterado para falso/desativado
    access_request.is_active = False
    access_request.save(update_fields=['is_active'])

    messages.error(request, f"Solicitação negada!")
    return redirect('admin-page')
