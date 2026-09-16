from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import Member, Department, AuditLog

# forms
from ..forms.member_form import MemberForm


@login_required
def list_member(request: HttpRequest) -> HttpResponse:
    """Tela que lista os membros"""

    if not request.user.has_perm('manager.view_member'):
        raise PermissionDenied()

    if request.method == 'POST':
        form = MemberForm(request.POST)

        department = get_object_or_404(Department, manager=request.user)

        if form.is_valid():
            member = form.save(commit=False)

            member.department = department
            member.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Member.__name__,
                object_id=member.id,
                changes={
                    'member_name': member.name
                }
            )

            messages.success(request, "Membro adicionado com sucesso!")
            return redirect('list-member')

        else:
            messages.error(request, "Erro ao adicionar usuário!")

    else:
        form = MemberForm()

    members = Member.objects.filter(department__manager=request.user)

    context = {
        'form': form,
        'members': members
    }

    return render(request, 'members/list.html', context)


@login_required
def create_member(request: HttpRequest) -> HttpResponse:
    """Tela para criar membro"""

    if not request.user.has_perm('manager.add_member'):
        raise PermissionDenied()

    if request.method == 'POST':
        form = MemberForm(request.POST)

        deparment = get_object_or_404(Department, manager=request.user)

        if form.is_valid():
            member = form.save(commit=False)

            member.department = deparment
            member.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Member.__name__,
                object_id=member.id,
                changes={
                    'member_name': member.name
                }
            )

            messages.success(request, "Membro adicionado com sucesso!")
            return redirect('list-member')

        else:
            messages.error(request, "Erro ao adicionar usuário!")

    else:
        form = MemberForm()

    return render(request, 'members/create.html', {'form': form})


@login_required
def update_member(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de editar membro"""

    if not request.user.has_perm('manager.change_member'):
        raise PermissionDenied()

    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)

        if form.is_valid():
            member = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Member.__name__,
                object_id=member.id,
                changes={
                    'name': member.name,
                    'department': str(member.department),
                    'role': str(member.role),
                    'function': str(member.function),
                    'is_active': str(member.is_active)
                }
            )

            messages.success(request, "Usuário atualizado com sucesso!")
            return redirect('list-member')

        else:
            messages.error(request, "Erro ao atualizar o usuário!")

    else:
        form = MemberForm(instance=member)

    context = {
        'form': form,
        'member': member
    }

    return render(request, 'members/update.html', context)


@login_required
def delete_member(request: HttpRequest, id: int) -> HttpResponse:
    """Deleta o membro pelo id enviado"""

    if not request.user.has_perm('manager.delete_member'):
        raise PermissionDenied()

    member = get_object_or_404(Member, id=id)

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Member.__name__,
        object_id=member.id,
        changes={
            'member_name': member.name
        }
    )

    member.delete()

    messages.success(request, "Membro deletado com sucesso!")
    return redirect('list-member')
