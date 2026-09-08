from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse

# models
from .models import (
    Organization,
    Department,
    Member,
    Process,
    ProcessStep
)

# forms
from .forms import (
    MemberForm,
    ProcessFrom,
    StepForm,
)


def general_vision(request: HttpRequest) -> HttpResponse:
    """Visão geral dos setores/seções, processos e membros"""

    org = get_object_or_404(Organization)

    context = {
        'org': org,
    }

    return render(request, 'manager/general_vision.html', context)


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



def create_member(request: HttpRequest) -> HttpResponse:
    """Tela para criar membro"""

    if request.method == 'POST':
        form = MemberForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('department')

    else:
        form = MemberForm()

    return render(request, 'members/create.html', {'form': form})


def list_process(request: HttpRequest) -> HttpResponse:
    """Tela que lista os processos do departamento para gerenciamento"""

    processes = Process.objects.filter(
        department__manager=request.user
    )

    context = {
        'processes': processes,
    }

    return render(request, 'process/list.html', context)


def create_process(request: HttpRequest) -> HttpResponse:
    """Tela para criar novo processo"""

    if request.method == 'POST':
        form = ProcessFrom(request.POST)

        if form.is_valid():
            form.save()

            return redirect('department')

    else:
        form = ProcessFrom()

    return render(request, 'process/create.html', {'form': form})


def steps(request: HttpRequest, id: int) -> HttpResponse:
    """Tela das etapas do processo"""

    process = get_object_or_404(Process, pk=id)

    steps = ProcessStep.objects.filter(process_id = id)

    context = {
        'process': process,
        'steps': steps
    }

    return render(request, 'process/steps.html', context)


def create_step(request: HttpRequest, id: int) -> HttpResponse:
    """Tela para criar etapa do processo"""

    process = get_object_or_404(Process, id=id)

    steps = ProcessStep.objects.filter(
        process=process
    )

    if request.method == 'POST':
        form = StepForm(request.POST)

        if form.is_valid():
            step = form.save(commit=False)

            step.process = process
            step.order = steps.count() + 1
            step.name = f"Passo {step.order:02d}"

            step.save()

            return redirect('steps', id=process.id)

    else:
        form = StepForm()

    context = {
        'form': form,
        'process': process,
        'steps': steps
    }

    return render(request, 'process/steps/create.html', context)
