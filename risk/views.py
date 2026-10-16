from django.shortcuts import render, get_object_or_404, get_list_or_404, redirect
from django.http import HttpRequest, HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# models
from .models import Risk
from manager.models import Department, Process, AuditLog

# forms
from .forms import RiskForm

# exceptions
from django.core.exceptions import PermissionDenied


@login_required
def process_risk(request: HttpRequest, id: int) -> HttpResponse:
    """Tela que lista os riscos"""

    # permissões
    perm_list: list = [
        'risk.add_risk',
        'risk.change_risk',
        'risk.delete_risk',
        'risk.view_risk'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    process = get_object_or_404(Process, id=id)

    if request.method == 'POST':
        form = RiskForm(request.POST, process_id=process)

        if form.is_valid():
            risk = form.save(commit=False)
            risk.process = process
            risk.order = Risk.objects.filter(
                process=risk.process
            ).count() + 1
            risk.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Risk.__name__,
                object_id=risk.id,
                changes={
                    'order': str(risk.order),
                    'process': str(risk.process),
                    'objective': str(risk.objective),
                    'inherent_risk': str(risk.inherent_risk),
                    'source_risk': str(risk.source_risk),
                    'vulnerability': str(risk.vulnerability),
                    'consequence': str(risk.consequence),
                    'probability_risk': str(risk.probability_risk),
                    'intensity_risk': str(risk.intensity_risk),
                    'preventive_control': str(risk.preventive_control),
                    'detection_control': str(risk.detection_control),
                    'contingency_plan': str(risk.contingency_plan),
                    'probability_control': str(risk.probability_control),
                    'intensity_control': str(risk.intensity_control),
                    'effectiveness_control': str(risk.effectiveness_control),
                    'effectiveness_detection': str(risk.effectiveness_detection),
                    'probability_monitoring': str(risk.probability_monitoring),
                    'intensity_monitoring': str(risk.intensity_monitoring)
                }
            )

            messages.success(request, "Risco adicionado com sucesso!")
            return redirect('process-risk', id=process.id)

        else:
            messages.error(request, "Erro ao adicionar risco!")

    else:
        form = RiskForm(process_id=process.id)

    risks = Risk.objects.filter(
        process=process,
        is_active=True
    )

    context = {
        'form': form,
        'risks': risks,
        'process': process
    }

    return render(request, 'risk/list.html', context)


# AJUSTAR MELHOR, COM BASE NO NOVO MODELO, REMOVER DEPARTMENT
@login_required
def update_risk(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de atualizar o risco"""

    if not request.user.has_perm('risk.change_risk'):
        raise PermissionDenied()

    risk = get_object_or_404(Risk, id=id)
    risks = get_list_or_404(Risk, process=risk.process.id) # como usa a mesma view de list, precisa para exibir os riscos

    if request.method == 'POST':
        form = RiskForm(data=request.POST, instance=risk, process_id=risk.process.id)

        if form.is_valid():
            form.save()

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.UPDATE,
                model_name=Risk.__name__,
                object_id=risk.id,
                changes={
                    'order': str(risk.order),
                    'process': str(risk.process),
                    'objective': str(risk.objective),
                    'inherent_risk': str(risk.inherent_risk),
                    'source_risk': str(risk.source_risk),
                    'vulnerability': str(risk.vulnerability),
                    'consequence': str(risk.consequence),
                    'probability_risk': str(risk.probability_risk),
                    'intensity_risk': str(risk.intensity_risk),
                    'preventive_control': str(risk.preventive_control),
                    'detection_control': str(risk.detection_control),
                    'contingency_plan': str(risk.contingency_plan),
                    'probability_control': str(risk.probability_control),
                    'intensity_control': str(risk.intensity_control),
                    'effectiveness_control': str(risk.effectiveness_control),
                    'effectiveness_detection': str(risk.effectiveness_detection),
                    'probability_monitoring': str(risk.probability_monitoring),
                    'intensity_monitoring': str(risk.intensity_monitoring)
                }
            )

            messages.success(request, "Risco atualizado com sucesso!")
            return redirect('process-risk', id=risk.process.id)

        else:
            messages.error(request, "Erro ao atualizar o risco!")

    else:
        form = RiskForm(instance=risk, process_id=risk.process.id)

    context = {
        'form': form,
        'risk': risk,
        'risks': risks,
        'process': risk.process,
        'editing': True,
    }

    return render(request, 'risk/list.html', context)


@login_required
def delete_risk(request: HttpRequest, id: int) -> HttpResponse:
    """Deleta o risco da id enviada"""

    if not request.user.has_perm('risk.delete_risk'):
        raise PermissionDenied()

    risk = get_object_or_404(Risk, id=id)
    risk.order = None
    risk.is_active = False
    risk.save(update_fields=['order', 'is_active'])

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.DELETE,
        model_name=Risk.__name__,
        object_id=risk.id,
        changes={
            'process': str(risk.process),
            'objective': str(risk.objective),
            'inherent_risk': str(risk.inherent_risk)
        }
    )

    # reorganiza a ordem dos riscos
    risks = Risk.objects.order_by('order')

    for index, risk in enumerate(risks, start=1):
        risk.order = index

    Risk.objects.bulk_update(risks, ['order'])

    messages.success(request, "Risco deletado com sucesso!")
    return redirect('process-risk', id=risk.process.id)
