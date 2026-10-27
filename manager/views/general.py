from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# Count
from django.db.models import Count, Q, Prefetch

# exceptions
from django.core.exceptions import PermissionDenied, FieldError

# models
from ..models import (
    Organization,
    Department,
    Member,
    Process,
    ProcessStep,
    Assignment,
    AuditLog,
)
from risk.models import Risk

# models risk
from risk.models import Risk


@login_required
def general_vision(request: HttpRequest) -> HttpResponse:
    """Visão geral dos setores/seções, processos e membros"""

    # permissões
    perm_list: list = [
        'manager.view_organization',
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try:
        org = Organization.objects.get()

    except Organization.DoesNotExist:
        messages.info(request, "Você precisar registrar uma organização primeiro!")
        return redirect('organization-page')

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
        'manager.view_assignment',
        'manager.view_department',
        'manager.view_organization',
        'manager.view_process',
        'manager.view_process_step',
        'risk.view_risk'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        # raise PermissionDenied()
        pass

    # Departamento
    department = get_object_or_404(Department, pk=id)

    # Membros
    try:
        members = Member.objects.filter(
            department=department,
            is_active=True
        ).prefetch_related(
            Prefetch(
                'assignment',
                queryset=Assignment.objects.filter(is_active=True)
            )
        )
        # ).annotate( # membro não tem esse campo, pra futuramente se tiver, ai sim é util.
        #     process_count=Count('processes')
        # )

    except FieldError as e:
        messages.error(request, "Não é possível ver as informações!")
        return redirect('general-vision')

    except TypeError as e:
        messages.error(request, "Não é possível ver as informações!")
        return redirect('general-vision')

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


@login_required
def process_vision(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de visão completa dos processos com seus objetivos/etapas"""

    # permissões
    perm_list: list = [
        'manager.view_process',
        'manager.view_process_step'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()


    process = get_object_or_404(Process, id=id, is_active=True)

    steps = ProcessStep.objects.filter(process=process, is_active=True)

    context = {
        'process': process,
        'steps': steps,
    }

    return render(request, "manager/components/steps.html", context)


@login_required
def risk_vision(request: HttpResponse, id: int) -> HttpResponse:
    """Tela de visão completa dos riscos"""

    # permissões
    perm_list: list = [
        'manager.view_process',
        'risk.view_risk'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    process = get_object_or_404(Process, id=id, is_active=True)

    risks = Risk.objects.filter(process=process, is_active=True)

    context = {
        'process': process,
        'risks': risks,
    }

    return render(request, "manager/components/risks.html", context)
