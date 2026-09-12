from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse

# models
from ..models import Process, ProcessStep

# forms
from ..forms.step_form import StepForm


@login_required
def steps(request: HttpRequest, id: int) -> HttpResponse:
    """Tela das etapas do processo"""

    process = get_object_or_404(Process, pk=id)
    
    steps = ProcessStep.objects.filter(process_id = id)

    context = {
        'process': process,
        'steps': steps
    }

    return render(request, 'process/steps.html', context)


@login_required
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
            step.order = process.steps.count() + 1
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


@login_required
def update_step(request: HttpRequest, process_id: int, step_id: int) -> HttpResponse:
    """Tela para editar uma etapa"""

    process = get_object_or_404(Process, id=process_id)

    step = get_object_or_404(ProcessStep, id=step_id)

    if request.method == 'POST':
        form = StepForm(request.POST, instance=step)

        if form.is_valid():
            form.save()

            return redirect('steps', id=process.id)

    else:
        form = StepForm(instance=step)

    context = {
        'form': form,
        'process': process,
        'step': step
    }

    return render(request, 'process/steps/update.html', context)


@login_required
def delete_step(request: HttpRequest, process_id: int, step_id: int) -> HttpResponse:
    """Deleta a etapa enviada no step_id"""

    step = get_object_or_404(
        ProcessStep,
        id=step_id,
        process_id=process_id
    )

    process = step.process # antes de apagar obtem o processo

    step.delete()

    # reorganizar os steps
    steps = process.steps.order_by('order')

    for index, step in enumerate(steps, start=1):
        step.order = index

    ProcessStep.objects.bulk_update(steps, ['order'])

    return redirect('steps', id=process.id)
