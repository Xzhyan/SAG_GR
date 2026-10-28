from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import (
    Department,
    Member,
    Process,
    AuditLog,
)

# forms
from ..forms.department_form import DepartmentForm


@login_required
def department(request: HttpRequest) -> HttpResponse:
    """Tela das seções e departamentos"""

    # permissões
    perm_list: list = [
        'manager.change_department',
        'manager.view_department'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    # tratamento do form de atualizar seção
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Department.__name__,
                object_id=department.id,
                changes={
                    'name': str(department.name),
                    'description': str(department.description)
                }
            )

            messages.success(request, "Departamento atualizado com sucesso!")
            return redirect('department')

        else:
            messages.error(request, "Erro ao atualizar o departamento!")

    else:
        form = DepartmentForm(instance=department)

    members = Member.objects.filter(
        department=department
    )

    processes = Process.objects.filter(
        department=department
    )

    context = {
        'form': form,
        'department': department,
        'members': members,
        'processes': processes
    }

    return render(request, 'manager/department.html', context)


@login_required
def change_department(request: HttpRequest, id: int) -> HttpResponse:
    """Tela do adminitrador"""

    department = get_object_or_404(Department, id=id)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Department.__name__,
                object_id=department.id,
                changes={
                    'name': str(department.name),
                    # 'manager': str(department.manager),
                    'description': str(department.description)
                }
            )

            messages.success(request, "Seção atualizada com sucesso!")
            return redirect('department-page')

        else:
            messages.error(request, "Erro ao atualizar a seção!")

    else:
        form = DepartmentForm(instance=department)

    departments = Department.objects.all()

    context = {
        'departments': departments,
        'department': department,
        'form': form,

        # pages
        'user_page': False,
        'department_page': True,

        'editing': True,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def delete_department(request:  HttpRequest, id: int) -> HttpResponse:
    """Deleta o departamento"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    department = get_object_or_404(Department, id=id)

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Department.__name__,
        object_id=department.id,
        changes={
            'name': str(department.name)
        }
    )

    department.delete()

    messages.success(request, "Seção deletada com sucesso!")
    return redirect('department-page')
