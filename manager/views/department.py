from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse

# models
from ..models import (
    Organization,
    Department,
    Member,
    Process,
)

# forms
from ..forms.department_form import DepartmentForm


@login_required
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


@login_required
def update_department(request: HttpRequest) -> HttpResponse:
    """Tela de editar o departamento"""

    department = get_object_or_404(Department, manager_id=request.user)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()

            return redirect('department')

    else:
        form = DepartmentForm(instance=department)

    context = {
        'form': form,
        'department': department
    }

    return render(request, 'manager/update_department.html', context)

