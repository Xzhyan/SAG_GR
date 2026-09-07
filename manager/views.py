from django.shortcuts import render

# models
from .models import (
    Organization,
    Department,
    Member,
    Process,
)


def general_vision(request):
    """Visão geral dos setores/seções, processos e membros"""

    orgs = Organization.objects.all()

    context = {
        'orgs': orgs,
    }

    return render(request, 'manager/general_vision.html', context)


def department(request):
    """Tela das seções e departamentos"""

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

