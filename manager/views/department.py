from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

# models
from ..models import (
    Organization,
    Department,
    Member,
    Process,
)


def department(request: HttpRequest) -> HttpResponse:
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
