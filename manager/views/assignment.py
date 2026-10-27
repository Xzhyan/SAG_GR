from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import (
    Member,
    Assignment,
    Department,
    AuditLog
)

# forms
from ..forms.assignment_form import AssignmentForm


@login_required
def list_assignments(request: HttpRequest) -> HttpResponse:
    """Tela das atribuições"""

    # permissões
    perm_list: list = [
        'manager.add_assignment',
        'manager.change_assignment',
        'manager.delete_assignment',
        'manager.view_assignment'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    if request.method == 'POST':
        form = AssignmentForm(request.POST, user=request.user)

        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.department = department
            assignment.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Assignment.__name__,
                object_id=assignment.id,
                changes={
                    'department': str(assignment.department),
                    'member': str(assignment.member),
                    'name': str(assignment.name),
                    'description': str(assignment.description)
                }
            )

            messages.success(request, "Atribuição adicionada com sucesso!")
            return redirect('list-assignment')

        else:
            messages.error(request, "Erro ao adicionar atribuição!")

    else:
        form = AssignmentForm(user=request.user)

    assignments = Assignment.objects.filter(
        department__manager=request.user,
        is_active=True
    )

    context = {
        'assignments': assignments,
        'form': form
    }

    return render(request, "assignment/list.html", context)


@login_required
def update_assignment(request: HttpRequest, id: int) -> HttpResponse:
    """Tela das atribuições"""

    # permissões
    perm_list: list = [
        'manager.add_assignment',
        'manager.change_assignment',
        'manager.delete_assignment',
        'manager.view_assignment',        
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    assignment = get_object_or_404(Assignment, id=id)

    if request.method == 'POST':
        form = AssignmentForm(request.POST, instance=assignment, user=request.user)

        if form.is_valid():
            changed_assignment = form.save(commit=False)
            changed_assignment.department = department
            changed_assignment.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Assignment.__name__,
                object_id=assignment.id,
                changes={
                    'department': str(assignment.department),
                    'member': str(assignment.member),
                    'name': str(assignment.name),
                    'description': str(assignment.description)
                }
            )

            messages.success(request, "Atribuição atualizada com sucesso!")
            return redirect('list-assignment')

        else:
            messages.error(request, "Erro ao atualizar atribuição!")

    else:
        form = AssignmentForm(instance=assignment, user=request.user)

    assignments = Assignment.objects.filter(
        department__manager=request.user,
        is_active=True
    )

    context = {
        'assignment': assignment,
        'assignments': assignments,
        'form': form,
        'editing': True
    }

    return render(request, "assignment/list.html", context)


@login_required
def delete_assignment(request: HttpRequest, id: int) -> HttpResponse:
    """Deleta a atribuição pelo id"""

    # permissões
    perm_list: list = [
        'manager.delete_assignment',
        'manager.view_assignment'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    assignment = get_object_or_404(Assignment, id=id)

    assignment.is_active=False
    assignment.save(update_fields=['is_active'])

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Assignment.__name__,
        object_id=assignment.id,
        changes={
            'department': str(assignment.department),
            'member': str(assignment.member),
            'name': str(assignment.name),
            'description': str(assignment.description)
        }
    )

    messages.success(request, "Atribuição deleta com sucesso!")
    return redirect('list-assignment')
