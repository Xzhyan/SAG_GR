from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import (
    Organization,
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

    if not request.user.has_perm('manager.view_department'):
        raise PermissionDenied()

    departments = Department.objects.filter(
        manager=request.user
    )

    members = Member.objects.filter(
        department__in=departments
    )

    processes = Process.objects.filter(
        department__in=departments
    )

    context = {
        'departments': departments,
        'members': members,
        'processes': processes
    }

    return render(request, 'manager/department.html', context)


@login_required
def update_department(request: HttpRequest) -> HttpResponse:
    """Tela de editar o departamento"""

    if not request.user.has_perm('manager.change_department'):
        raise PermissionDenied()

    department = get_object_or_404(Department, manager_id=request.user)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            dpt_updated = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Department.__name__,
                object_id=dpt_updated.id,
                changes={
                    'name': dpt_updated.name,
                    'description': dpt_updated.description
                }
            )

            messages.success(request, "Departamento atualizado com sucesso!")
            return redirect('department')

        else:
            messages.error(request, "Erro ao atualizar o departamento!")

    else:
        form = DepartmentForm(instance=department)

    context = {
        'form': form,
        'department': department
    }

    return render(request, 'manager/update_department.html', context)

