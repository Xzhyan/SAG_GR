from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# Count
from django.db.models import Count, Q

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

# models risk
from risk.models import Risk

# forms
from ..forms.department_form import DepartmentForm


@login_required
def department(request: HttpRequest) -> HttpResponse:
    """Tela das seções e departamentos"""

    # permissões
    perm_list: list = [
        'manager.view_department',
        'manager.view_updatedepartment'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção/Departamento")
        return redirect('user-login')

    # tratamento do form de atualizar seção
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


def full_vision(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de visão geral da seção/departamento selecionado"""

    # Departamento
    department = get_object_or_404(Department, pk=id)

    # Processos
    processes = Process.objects.filter(department=department)

    # Membros
    members = Member.objects.filter(department=department)

    # Contagem de membros por função
    member_func_counts = members.values(
        'function__name'
    ).annotate(
        total=Count('id')
    )

    # Contagem de processos por membro
    count_process_per_member = members.annotate(
        process_count=Count('processes')
    )

    # Riscos
    risks = Risk.objects.filter(department=department)

    # Contagem de riscos por nível
    risk_levels = risks.aggregate(
        very_low=Count('id', filter=Q(level=Risk.Level.VERY_LOW)),
        low=Count('id', filter=Q(level=Risk.Level.LOW)),
        medium=Count('id', filter=Q(level=Risk.Level.MEDIUM)),
        high=Count('id', filter=Q(level=Risk.Level.HIGH)),
        very_high=Count('id', filter=Q(level=Risk.Level.VERY_HIGH))
    )


    context = {
        'department': department,
        'processes': processes,
        'process_count': len(processes),
        'count_process_per_member': count_process_per_member,
        'members': members,
        'members_count': len(members),
        'member_func_counts': member_func_counts,
        'risks': risks,
        'risks_count': len(risks),
        'risk_levels': risk_levels,
    }

    return render(request, 'manager/full_vision.html', context)
