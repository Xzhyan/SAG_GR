from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import Department, Process, AuditLog

# forms
from ..forms.process_form import ProcessForm


@login_required
def list_process(request: HttpRequest) -> HttpResponse:
    """Tela que lista os processos do departamento para gerenciamento"""

    if not request.user.has_perm('manager.view_process'):
        raise PermissionDenied()

    processes = Process.objects.filter(
        department__manager=request.user
    )

    form = ProcessForm()

    context = {
        'form': form,
        'processes': processes,
    }

    return render(request, 'process/list.html', context)


@login_required
def create_process(request: HttpRequest) -> HttpResponse:
    """Tela para criar novo processo"""

    if not request.user.has_perm('manager.add_process'):
        raise PermissionDenied()

    if request.method == 'POST':
        department = get_object_or_404(Department, manager=request.user)
  
        index: int = 0
        created_processes: list = []

        while f"process_{index}_name" in request.POST:
            data = {
                'name': request.POST.get(
                    f"process_{index}_name"
                ),
                'owner': request.POST.get(
                    f"process_{index}_owner"
                ),
                'description': request.POST.get(
                    f"process_{index}_description"
                )
            }

            form = ProcessForm(data, user=request.user)

            if form.is_valid():
                process = form.save(commit=False)
                process.department = department
                process.save()

                created_processes.append(process)

                AuditLog.objects.create(
                    modified_by=request.user,
                    action=AuditLog.Action.CREATE,
                    model_name=Process.__name__,
                    object_id=process.id,
                    changes={
                        'process_name': process.name,
                        'department': str(department.name),
                        'owner': str(process.owner),
                        'description': str(process.description)
                    }
                )

            else:
                messages.error(request, "Erro ao criar processo!")

            index += 1

        if created_processes:
            messages.success(request, "Processo criado com sucesso!")
            return redirect('list-process')

    else:
        form = ProcessForm(user=request.user)

    return render(request, 'process/create.html', {'form': form})


@login_required
def update_process(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de editar o processo"""

    if not request.user.has_perm('manager.change_process'):
        raise PermissionDenied()

    process = get_object_or_404(Process, id=id)

    if request.method == 'POST':
        form = ProcessForm(request.POST, instance=process)

        if form.is_valid():
            process = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Process.__name__,
                object_id=process.id,
                changes={
                    'process_name': process.name,
                    'department': str(process.department),
                    'owner': str(process.owner),
                    'description': str(process.description)
                }
            )

            messages.success(request, "Processo atualizado com sucesso!")
            return redirect('list-process')

        else:
            messages.error(request, "Erro ao atualizar o processo!")

    else:
        form = ProcessForm(instance=process)

    context = {
        'form': form,
        'process': process
    }

    return render(request, 'process/update.html', context)


@login_required
def delete_process(request: HttpRequest, id: int) -> HttpResponse:
    """Deletar processo"""

    if not request.user.has_perm('manager.delete_process'):
        raise PermissionDenied()

    process = get_object_or_404(Process, id=id)

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Process.__name__,
        object_id=process.id,
        changes={
            'process_name': process.name,
            'department': str(process.department),
            'owner': str(process.owner),
            'description': str(process.description)
        }
    )

    process.delete()

    messages.success(request, "Processo deletado com sucesso!")
    return redirect('list-process')
