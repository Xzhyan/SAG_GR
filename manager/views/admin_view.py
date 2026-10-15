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
from ..forms.organization_form import OrganizationForm
from users.forms import ChangeUserForm # form para editar usuário


@login_required
def admin_page(request: HttpRequest) -> HttpResponse:
    """Tela do adminitrador"""

    access_requests = AccessRequest.objects.filter(is_active=True)

    users = User.objects.filter(
        
        is_active=True
    )

    # form
    form_department = DepartmentForm()
   
    context = {
        'form_department': form_department,
        'users': users,
        'access_requests': access_requests,

        # pages
        'user_page': True,
        'department_page': False,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def change_user(request: HttpRequest, id: int) -> HttpResponse:
    """Atualiza o usuário"""

    user = get_object_or_404(User, id=id)

    if request.method == 'POST':
        form_user = ChangeUserForm(request.POST, instance=user)

        if form_user.is_valid():
            form_user.save()

            messages.success(request, "Usuário atualizado com sucesso!")

        else:
            messages.error(request, "Erro ao atualizar o usuário!")

    else:
        form_user = ChangeUserForm(instance=user)

    users = User.objects.filter(is_active=True) # para manter a lista de users

    context = {
        'users': users,
        'user': user,
        'form_user': form_user,

        # pages
        'org_page': False,
        'user_page': True,
        'department_page': False,

        'editing': True,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def delete_user(request: HttpRequest, id: int) -> HttpResponse:
    """Deletar o usuário pelo id"""

    user = get_object_or_404(User, id=id)

    user.is_active=False
    user.save()

    messages.success(request, "Usuário deletado com sucesso!")
    return redirect('admin-page')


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


@login_required
def department_page(request: HttpRequest) -> HttpResponse:
    """Cria um novo departamento"""

    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            department = form
            department.save()

            messages.success(request, "Nova seção adicionada com sucesso!")

        else:
            messages.error(request, "Erro ao adicionar a seção!")

    else:
        form = DepartmentForm()

    departments = Department.objects.all()

    context = {
        'form': form,
        'departments': departments,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': True,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def organization_page(request: HttpRequest) -> HttpResponse:
    """Tela da organização"""

    if request.method == 'POST':
        form = OrganizationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Organização criada com sucesso!")
            messages.info(request, "Agora você já pode iniciar os trabalhos...")
            return redirect('admin-page')

    else:
        form = OrganizationForm()

    org = Organization.objects.first()

    context = {
        'form': form,
        'org': org,

        # pages
        'org_page': True,
        'user_page': False,
        'department_page': False,
    }

    return render(request, 'admin/admin_page.html', context)
