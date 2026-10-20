from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.db.models import Prefetch

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import Member, Department, AuditLog, Assignment

# forms
from ..forms.member_form import MemberForm


@login_required
def list_member(request: HttpRequest) -> HttpResponse:
    """Tela que lista os membros"""

    # permissões
    perm_list: list = [
        'manager.add_member',
        'manager.change_member',
        'manager.delete_member',
        'manager.view_member'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    if request.method == 'POST': # Trata o form de criação tbm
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
                    'name': member.name,
                    'department': str(member.department),
                    'role': str(member.role),
                    'function': str(member.function),
                    'is_active': str(member.is_active)
                }
            )

            messages.success(request, "Membro adicionado com sucesso!")
            return redirect('list-member')

        else:
            messages.error(request, "Erro ao adicionar usuário!")

    else:
        form = MemberForm()

    members = Member.objects.filter(
        department__manager=request.user,
        is_active=True
    ).prefetch_related(
        Prefetch(
            'assignment',
            queryset=Assignment.objects.filter(is_active=True)
        )
    )

    context = {
        'form': form,
        'members': members
    }

    return render(request, 'members/list.html', context)


@login_required
def update_member(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de editar membro"""

    if not request.user.has_perm('manager.change_member'):
        raise PermissionDenied()

    member = get_object_or_404(
        Member, 
        id=id,
        department__manager=request.user,
        is_active=True
    )

    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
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

    members = Member.objects.filter(
        department__manager=request.user,
        is_active=True    
    ).prefetch_related(
        Prefetch(
            'assignment',
            queryset=Assignment.objects.filter(is_active=True)
        )
    )

    context = {
        'form': form,
        'member': member,
        'members': members,
        'editing': True
    }

    return render(request, 'members/list.html', context)


@login_required
def delete_member(request: HttpRequest, id: int) -> HttpResponse:
    """Deleta o membro pelo id enviado"""

    if not request.user.has_perm('manager.delete_member'):
        raise PermissionDenied()

    member = get_object_or_404(Member, id=id)
    member.is_active=False
    member.save(update_fields=['is_active'])

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Member.__name__,
        object_id=member.id,
        changes={
            'name': member.name,
            'department': str(member.department)
        }
    )

    messages.success(request, "Membro deletado com sucesso!")
    return redirect('list-member')
