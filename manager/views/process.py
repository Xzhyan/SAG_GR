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

    # permissões
    perm_list: list = [
        'manager.add_process',
        'manager.change_process',
        'manager.delete_process',
        'manager.view_process'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    if request.method == 'POST': # Trata o form de criação tbm
        department = get_object_or_404(Department, manager=request.user)

        form = ProcessForm(request.POST)

        if form.is_valid():
            process = form.save(commit=False)
            process.department = department
            process.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Process.__name__,
                object_id=process.id,
                changes={
                    'process_name': process.name,
                    'department': str(department.name),
                    'assignment': str(process.assignment),
                    'description': str(process.description)
                }
            )

            messages.success(request, "Processo adicionado com sucesso!")
            return redirect('list-process')

        else:
            messages.error(request, "Houve um problema ao adicionar o processo!")

    else:
        form = ProcessForm(user=request.user)

    processes = Process.objects.filter(
        department__manager=request.user,
        is_active=True
    )

    context = {
        'form': form,
        'processes': processes,
    }

    return render(request, 'process/list.html', context)


@login_required
def update_process(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de editar o processo"""

    # permissões
    perm_list: list = [
        'manager.change_process',
        'manager.view_process'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    process = get_object_or_404(
        Process,
        id=id,
        is_active=True
    )

    if request.method == 'POST':
        form = ProcessForm(user=request.user, data=request.POST, instance=process)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Process.__name__,
                object_id=process.id,
                changes={
                    'process_name': process.name,
                    'department': str(process.department),
                    'assignment': str(process.assignment),
                    'description': str(process.description)
                }
            )

            messages.success(request, "Processo atualizado com sucesso!")
            return redirect('list-process')

        else:
            messages.error(request, "Erro ao atualizar o processo!")

    else:
        form = ProcessForm(user=request.user, instance=process)

        form.fields['description'].widget.attrs.update({
            'class': 'w-full h-28 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none'
        })

    processes = Process.objects.filter(
        department__manager=request.user
    )

    context = {
        'form': form,
        'processes': processes,
        'process': process,
        'editing': True,
    }

    return render(request, 'process/list.html', context)


@login_required
def delete_process(request: HttpRequest, id: int) -> HttpResponse:
    """Deletar processo"""

    if not request.user.has_perm('manager.delete_process'):
        raise PermissionDenied()

    process = get_object_or_404(Process, id=id)
    process.is_active = False
    process.save(update_fields=['is_active'])

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Process.__name__,
        object_id=process.id,
        changes={
            'process_name': process.name,
            'department': str(process.department),
        }
    )

    messages.success(request, "Processo deletado com sucesso!")
    return redirect('list-process')
