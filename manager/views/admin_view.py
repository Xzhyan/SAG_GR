from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.db import transaction

# exceptions
from django.core.exceptions import PermissionDenied

# model de usuario
from django.contrib.auth import get_user_model
User = get_user_model()

# models
from ..models import Organization, Department, AuditLog, Function, MemberRole
from users.models import AccessRequest
from risk.models import SourceRisk

# forms
from ..forms.department_form import DepartmentForm
from ..forms.organization_form import OrganizationForm
from ..forms.function_form import FunctionForm
from ..forms.role_form import MemberRoleForm
from users.forms import ChangeUserForm # form para editar usuário
from risk.forms import SourceRiskForm


@login_required
def admin_page(request: HttpRequest) -> HttpResponse:
    """Tela do adminitrador"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    access_requests = AccessRequest.objects.filter(is_active=True)

    users = User.objects.filter(
        
        is_active=True
    )
   
    context = {
        'users': users,
        'access_requests': access_requests,

        # pages
        'org_page': False,
        'user_page': True,
        'department_page': False,
        'risk_page': False,
        'function_page': False,
        'member_role_page': False,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def change_user(request: HttpRequest, id: int) -> HttpResponse:
    """Atualiza o usuário"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    user = get_object_or_404(User, id=id)

    if request.method == 'POST':
        form_user = ChangeUserForm(request.POST, instance=user)

        if form_user.is_valid():
            form_user.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=User.__name__,
                object_id=user.id,
                changes={
                    'role': str(user.role),
                    'groups': list(
                        user.groups.values_list('name', flat=True)
                    ),
                }
            )

            messages.success(request, "Usuário atualizado com sucesso!")
            return redirect('admin-page')

        else:
            messages.error(request, "Erro ao atualizar o usuário!")

    else:
        form_user = ChangeUserForm(instance=user)

    users = User.objects.filter(is_active=True) # para manter a lista de users

    context = {
        'users': users,
        'user': user,
        'form_user': form_user,

        # pages
        'org_page': False,
        'user_page': True,
        'department_page': False,
        'risk_page': False,
        'function_page': False,
        'member_role_page': False,

        'editing': True,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def delete_user(request: HttpRequest, id: int) -> HttpResponse:
    """Deletar o usuário pelo id"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    user = get_object_or_404(User, id=id)

    user.is_active=False
    user.save()

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=User.__name__,
        object_id=user.id,
        changes={
            'username': str(user.username),
            'is_active': str(user.is_active)
        }
    )

    messages.success(request, "Usuário deletado com sucesso!")
    return redirect('admin-page')


def access_authorize(request: HttpRequest, id: int) -> HttpResponse:
    """Autoriza o acesso"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    access_request = get_object_or_404(AccessRequest, id=id, is_active=True)

    with transaction.atomic():
        department = access_request.department

        # O primeiro processo é definir o usuário solicitante como gestor da seção solicitada
        department.manager = access_request.user
        department.save(update_fields=['manager'])

        # Dps a solicitação tem seu estado desativado
        access_request.is_active = False
        access_request.save(update_fields=['is_active'])

    messages.success(request, f"O usuário {access_request.user} foi autorizado!")
    return redirect('admin-page')


def access_deny(request: HttpRequest, id: int) -> HttpResponse:
    """Nega o acesso"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    access_request = get_object_or_404(AccessRequest, id=id, is_active=True)

    # Ao negar o acesso, o estado da solicitação é alterado para falso/desativado
    access_request.is_active = False
    access_request.save(update_fields=['is_active'])

    messages.error(request, f"Solicitação negada!")
    return redirect('admin-page')


@login_required
def department_page(request: HttpRequest) -> HttpResponse:
    """Cria um novo departamento"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            department = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Department.__name__,
                object_id=department.id,
                changes={
                    'name': str(department.name),
                    'description': str(department.description)
                }
            )

            messages.success(request, "Nova seção adicionada com sucesso!")
            return redirect('department-page')

        else:
            messages.error(request, "Erro ao adicionar a seção!")

    else:
        form = DepartmentForm()

    departments = Department.objects.all()

    context = {
        'form': form,
        'departments': departments,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': True,
        'risk_page': False,
        'function_page': False,
        'member_role_page': False,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def organization_page(request: HttpRequest) -> HttpResponse:
    """Tela da organização"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    if request.method == 'POST':
        form = OrganizationForm(request.POST)

        if form.is_valid():
            org = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Organization.__name__,
                object_id=org.id,
                changes={
                    'name': str(org.name)
                }
            )

            messages.success(request, "Organização criada com sucesso!")
            messages.info(request, "Agora você já pode iniciar os trabalhos...")
            return redirect('admin-page')

    else:
        form = OrganizationForm()

    org = Organization.objects.first()

    if org: # para controlar os forms do frontend
        org_exists = True

    else:
        org_exists = False

    context = {
        'form': form,
        'org': org,
        'org_exists': org_exists,

        # pages
        'org_page': True,
        'user_page': False,
        'department_page': False,
        'risk_page': False,
        'function_page': False,
        'member_role_page': False,
    }

    return render(request, 'admin/admin_page.html', context)

@login_required
def change_organization(request: HttpRequest, id: int) -> HttpResponse:
    """Tela da organização"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    org = Organization.objects.filter(id=id).first()

    if request.method == 'POST':
        form = OrganizationForm(request.POST, instance=org)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Organization.__name__,
                object_id=org.id,
                changes={
                    'name': str(org.name),
                    'acronym': str(org.acronym),
                    'code': str(org.code),
                    'linked': str(org.linked),
                    'cnpj': str(org.cnpj),
                    'email': str(org.email),
                    'phone': str(org.phone),
                    'address': str(org.address),
                    'city': str(org.city),
                    'state': str(org.state),
                }
            )

            messages.success(request, "Organização atualizada com sucesso!")
            return redirect('organization-page')

        else:
            messages.error(request, "Erro ao atualizar a organização!")

    else:
        form = OrganizationForm(instance=org)

    context = {
        'form': form,
        'org': org,
        'org_exists': False,

        # pages
        'org_page': True,
        'user_page': False,
        'department_page': False,
        'risk_page': False,
        'function_page': False,
        'member_role_page': False,

        'editing': True
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def risk_page(request: HttpRequest) -> HttpResponse:
    """Tela de dos riscos"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    if request.method == 'POST':
        form = SourceRiskForm(request.POST)

        if form.is_valid():
            source = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=SourceRisk.__name__,
                object_id=source.id,
                changes={
                    'name': str(source.name),
                    'description': str(source.description)
                }
            )

            messages.success(request, "Fonte de risco adicionada com sucesso!")
            return redirect('risk-page')

        else:
            messages.error(request, "Erro ao adicionar a fonte de risco!")

    else:
        form = SourceRiskForm()

    # fontes de riscos
    sources = SourceRisk.objects.all()

    context = {
        'form': form,
        'sources': sources,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': False,
        'risk_page': True,
        'function_page': False,
        'member_role_page': False,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def change_source_risk(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de dos riscos"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    source = get_object_or_404(SourceRisk, id=id)

    if request.method == 'POST':
        form = SourceRiskForm(request.POST, instance=source)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=SourceRisk.__name__,
                object_id=source.id,
                changes={
                    'name': str(source.name),
                    'description': str(source.description)
                }
            )

            messages.success(request, "Fonte de risco atualizada com sucesso!")
            return redirect('risk-page')

        else:
            messages.error(request, "Erro ao atualizar a fonte de risco!")

    else:        
        form = SourceRiskForm(instance=source)

    # fontes de riscos
    sources = SourceRisk.objects.all()

    context = {
        'form': form,
        'source': source,
        'sources': sources,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': False,
        'risk_page': True,
        'function_page': False,
        'member_role_page': False,

        'editing': True
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def delete_source_risk(request: HttpResponse, id: int) -> HttpResponse:
    """Deleta a fonte de risco"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    source = get_object_or_404(SourceRisk, id=id)

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=SourceRisk.__name__,
        object_id=source.id,
        changes={
            'name': str(source.name),
            'description': str(source.description)
        }
    )

    source.delete()

    messages.success(request, "Fonte de risco deletada com sucesso!")
    return redirect('risk-page')


@login_required
def function_page(request: HttpRequest) -> HttpResponse:
    """Tela de funções"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    if request.method == 'POST':
        form = FunctionForm(request.POST)

        if form.is_valid():
            function = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Function.__name__,
                object_id=function.id,
                changes={
                    'name': str(function.name),
                    'description': str(function.description)
                }
            )

            messages.success(request, "Nova função registrada com sucesso!")
            return redirect('function-page')

        else:
            messages.error(request, "Erro ao adicionar nova função")

    else:
        form = FunctionForm()

    functions = Function.objects.all()

    context = {
        'form': form,
        'functions': functions,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': False,
        'risk_page': False,
        'function_page': True,
        'member_role_page': False,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def change_function(request: HttpRequest, id: int) -> HttpResponse:
    """Editar função pelo id"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    function = get_object_or_404(Function, id=id)

    if request.method == 'POST':
        form = FunctionForm(request.POST, instance=function)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Function.__name__,
                object_id=function.id,
                changes={
                    'name': str(function.name),
                    'description': str(function.description)
                }
            )

            messages.success(request, "Função atualizada com sucesso!")
            return redirect('function-page')

        else:
            messages.error(request, "Erro ao atualizar função!")

    else:
        form = FunctionForm(instance=function)

    functions = Function.objects.all()

    context = {
        'form': form,
        'function': function,
        'functions': functions,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': False,
        'risk_page': False,
        'function_page': True,
        'member_role_page': False,

        'editing': True
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def delete_function(request: HttpResponse, id: int) -> HttpResponse:
    """Deleta a função pelo id"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    function = get_object_or_404(Function, id=id)

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Function.__name__,
        object_id=function.id,
        changes={
            'name': str(function.name),
            'description': str(function.description)
        }
    )

    function.delete()

    messages.success(request, "Função deletada com sucesso!")
    return redirect('function-page')


@login_required
def member_role_page(request: HttpRequest) -> HttpResponse:
    """Tela de funções"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    if request.method == 'POST':
        form = MemberRoleForm(request.POST)

        if form.is_valid():
            member_role = form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=MemberRole.__name__,
                object_id=member_role.id,
                changes={
                    'name': str(member_role.name)
                }
            )

            messages.success(request, "Novo cargo adicionado com sucesso!")
            return redirect('member-role-page')

        else:
            messages.error(request, "Erro ao adicionar novo cargo!")

    else:
        form = MemberRoleForm()

    roles = MemberRole.objects.all()

    context = {
        'form': form,
        'roles': roles,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': False,
        'risk_page': False,
        'function_page': False,
        'member_role_page': True,
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def change_member_role(request: HttpRequest, id: int) -> HttpResponse:
    """Editar cargo pelo id"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    role = get_object_or_404(MemberRole, id=id)

    if request.method == 'POST':
        form = MemberRoleForm(request.POST, instance=role)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=MemberRole.__name__,
                object_id=role.id,
                changes={
                    'name': str(role.name)
                }
            )

            messages.success(request, "Cargo atualizado com sucesso!")
            return redirect('member-role-page')

        else:
            messages.error(request, "Erro ao atualizar cargo!")

    else:
        form = MemberRoleForm(instance=role)

    roles = MemberRole.objects.all()

    context = {
        'form': form,
        'role': role,
        'roles': roles,

        # pages
        'org_page': False,
        'user_page': False,
        'department_page': False,
        'risk_page': False,
        'function_page': False,
        'member_role_page': True,

        'editing': True
    }

    return render(request, 'admin/admin_page.html', context)


@login_required
def delete_member_role(request: HttpResponse, id: int) -> HttpResponse:
    """Deleta o cargo pelo id"""

    # verificação de usuário admin
    if not request.user.is_staff:
        raise PermissionDenied()

    role = get_object_or_404(MemberRole, id=id)

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=MemberRole.__name__,
        object_id=role.id,
        changes={
            'name': str(role.name)
        }
    )

    role.delete()

    messages.success(request, "Cargo deletado com sucesso!")
    return redirect('member-role-page')


