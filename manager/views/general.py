from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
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


@login_required
def general_vision(request: HttpRequest) -> HttpResponse:
    """Visão geral dos setores/seções, processos e membros"""

    # permissões
    perm_list: list = [
        'manager.view_department',
        'manager.view_organization'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    org = get_object_or_404(Organization)

    departments = Department.objects.all()

    context = {
        'org': org,
        'departments': departments
    }

    return render(request, 'manager/general_vision.html', context)


@login_required
def full_vision(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de visão geral da seção/departamento selecionado"""

    # permissões
    perm_list: list = [
        'manager.view_department',
        'manager.view_member',
        'manager.view_organization',
        'manager.view_process',
        'manager.view_processstep',
        'risk.view_risk',
    ]

    for perm in perm_list:
        print(perm, request.user.has_perm(perm))

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    # Departamento
    department = get_object_or_404(Department, pk=id)

    # Processos
    processes = Process.objects.filter(department=department).prefetch_related('steps')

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
    risks = Risk.objects.filter(process__department=department)

    # Contagem de riscos por nível
    # risk_levels = risks.aggregate(
    #     very_low=Count('id', filter=Q(level=Risk.Level.VERY_LOW)),
    #     low=Count('id', filter=Q(level=Risk.Level.LOW)),
    #     medium=Count('id', filter=Q(level=Risk.Level.MEDIUM)),
    #     high=Count('id', filter=Q(level=Risk.Level.HIGH)),
    #     very_high=Count('id', filter=Q(level=Risk.Level.VERY_HIGH))
    # )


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
        # 'risk_levels': risk_levels,
    }

    return render(request, 'manager/full_vision.html', context)
