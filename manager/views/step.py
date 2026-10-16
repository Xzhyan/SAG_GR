from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import Department, Process, ProcessStep, AuditLog

# forms
from ..forms.step_form import StepForm, UpdateStepForm


@login_required
def steps(request: HttpRequest, id: int) -> HttpResponse:
    """Tela das etapas do processo"""

    # permissões
    perm_list: list = [
        'manager.add_processstep',
        'manager.change_processstep',
        'manager.delete_processstep',
        'manager.view_processstep'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    process = get_object_or_404(Process, pk=id, is_active=True)

    if request.method == 'POST':
        index: int = 0
        created_steps: list = []

        while f"step_{index}_description" in request.POST:
            data = {
                'description': request.POST.get(
                    f"step_{index}_description"
                ),
                'department_involved': request.POST.get(
                    f"step_{index}_department_involved"
                ),
                'external_department': request.POST.get(
                    f"step_{index}_external_department"
                )
            }

            form = StepForm(data)

            if form.is_valid():
                step = form.save(commit=False)
                step.process = process
                step.order = process.steps.count() + 1
                step.save()

                created_steps.append(step) # salva na lista de etapas já criadas

                AuditLog.objects.create(
                    modified_by=request.user,
                    action=AuditLog.Action.CREATE,
                    model_name=ProcessStep.__name__,
                    object_id=step.id,
                    changes={
                        'process': str(step.process),
                        'order': str(step.order),
                        'description': str(step.description),
                        'department_involved': str(step.department_involved),
                        'external_department': str(step.external_department)
                    }
                )

            else:
                messages.error(request, f"Erro ao criar etapa {index + 1}: {form.errors}!")

            index += 1 # segue a ordem númerica do indice/etapas

        # depois de todas as etapas criadas ele redireciona
        if created_steps:
            messages.success(request, "Etapas criadas com sucesso!")
            return redirect('steps', id=process.id)    

    else:
        form = StepForm()

    steps = ProcessStep.objects.filter(process=process, is_active=True).order_by('order')

    # step order
    last_step = steps.last()
    next_order = last_step.order + 1 if last_step else 1

    context = {
        'form': form,
        'process': process,
        'steps': steps,
        'next_order': next_order
    }

    return render(request, 'process/steps/list.html', context)

@login_required
def update_step(request: HttpRequest, process_id: int, step_id: int) -> HttpResponse:
    """Tela para editar uma etapa"""

    # permissões
    perm_list: list = [
        'manager.add_processstep',
        'manager.change_processstep',
        'manager.delete_processstep',
        'manager.view_processstep'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    process = get_object_or_404(Process, id=process_id, is_active=True)

    step = get_object_or_404(ProcessStep, id=step_id, is_active=True)

    if request.method == 'POST':
        form = UpdateStepForm(request.POST, instance=step)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=ProcessStep.__name__,
                object_id=step.id,
                changes={
                    'process': str(step.process),
                    'order': str(step.order),
                    'description': str(step.description),
                    'department_involved': str(step.department_involved),
                    'external_department': str(step.external_department)
                }
            )

            messages.success(request, "Etapa atualizada com sucesso!")
            return redirect('steps', id=process.id)

        else:
            messages.error(request, "Erro ao atualizar a etapa!")

    else:
        form = UpdateStepForm(instance=step)

    steps = ProcessStep.objects.filter(process=process, is_active=True).order_by('order')

    # step order
    last_step = steps.last()
    next_order = last_step.order + 1 if last_step else 1

    context = {
        'form': form,
        'process': process,
        'step': step,
        'steps': steps,
        'next_order': next_order,
        'editing': True,
    }

    return render(request, 'process/steps/list.html', context)


@login_required
def delete_step(request: HttpRequest, process_id: int, step_id: int) -> HttpResponse:
    """Deleta a etapa enviada no step_id"""

    if not request.user.has_perm('manager.delete_processstep'):
        raise PermissionDenied()

    step = get_object_or_404(
        ProcessStep,
        id=step_id,
        process_id=process_id,
        is_active=True
    )

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=ProcessStep.__name__,
        object_id=step.id,
        changes={
            'process': str(step.process),
            'description': str(step.description),
        }
    )

    process = step.process # antes de apagar obtem o processo

    step.order = None
    step.is_active = False
    step.save(update_fields=['order', 'is_active'])

    # reorganizar os steps
    steps = process.steps.filter(
        is_active=True
    ).order_by('order')

    for index, step in enumerate(steps, start=1):
        step.order = index

    ProcessStep.objects.bulk_update(steps, ['order'])

    messages.success(request, "Etapa deleta com sucesso!")
    return redirect('steps', id=process.id)
