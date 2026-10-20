from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse

# Count
from django.db.models import Count, Q, Prefetch

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import (
    Organization,
    Department,
    Member,
    Process,
    Assignment,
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

    # Membros
    members = Member.objects.filter(
        department=department,
        is_active=True
    ).prefetch_related(
        Prefetch(
            'assignment',
            queryset=Assignment.objects.filter(is_active=True)
        )
    ).annotate(
        process_count=Count('processes')
    )

    # Processos
    processes = Process.objects.filter(
        department=department,
        is_active=True
    ).prefetch_related('steps')

    # Riscos
    risks = Risk.objects.filter(process__department=department)

    context = {
        'department': department,

        # Membros
        'members': members,
        'member_count': len(members),

        # Processos
        'processes': processes,
        'process_count': len(processes),

        # Riscos
        'risks': risks,
        'risk_count': len(risks)
    }

    return render(request, 'manager/full_vision.html', context)
