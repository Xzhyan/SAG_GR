from django.shortcuts import render, get_object_or_404, get_list_or_404, redirect
from django.http import HttpRequest, HttpResponse
from django.contrib import messages

# models
from .models import Risk
from manager.models import Department, Process, AuditLog

# forms
from .forms import RiskForm

def list_risk(request: HttpRequest) -> HttpResponse:
    """Tela que lista os riscos"""

    department = get_object_or_404(Department, manager=request.user)

    process_risks = Process.objects.filter(
        department=department,
        risks__isnull=False
    ).prefetch_related("risks").distinct()

    if request.method == 'POST':
        form = RiskForm(request.POST)

        if form.is_valid():
            risk = form.save(commit=False)
            risk.department = department
            risk.order = Risk.objects.filter(
                department=department,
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
                    'department': str(risk.department),
                    'process': str(risk.process),
                    'objective': str(risk.objective),
                    'inherent_risk': str(risk.inherent_risk),
                    'source_risk': str(risk.source_risk),
                    'vulnerability': str(risk.vulnerability),
                    'consequence': str(risk.consequence),
                    'preventive_control': str(risk.preventive_control),
                    'detection_control': str(risk.detection_control),
                }
            )

            messages.success(request, "Risco adicionado com sucesso!")
            return redirect('list-risk')

        else:
            messages.error(request, "Erro ao adicionar risco!")

    else:
        form = RiskForm(user=request.user)

    context = {
        'form': form,
        'process_risks': process_risks,
    }

    return render(request, 'risk/list.html', context)


def update_risk(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de atualizar o risco"""

    department = get_object_or_404(Department, manager=request.user)

    process_risks = Process.objects.filter(
        department=department,
        risks__isnull=False
    ).prefetch_related("risks").distinct()

    risk = get_object_or_404(Risk, id=id)

    if request.method == 'POST':
        form = RiskForm(user=request.user, request=request.POST, instance=risk)

        if form.is_valid():
            risk = form.save()

            messages.success(request, "Risco atualizado com sucesso!")
            return redirect('list-risk')

        else:
            messages.error(request, "Erro ao atualizar o risco!")

    else:
        form = RiskForm(instance=risk)

    context = {
        'form': form,
        'process_risks': process_risks,
        'risk': risk,
        'editing': True,
    }

    return render(request, 'risk/list.html', context)


def delete_risk(request: HttpRequest, id: int) -> HttpResponse:
    """Deleta o risco da id enviada"""

    # if not request.user.has_perm('risk.delete_risk')

    risk = get_object_or_404(Risk, pk=id)

    AuditLog.objects.create(
        modified_by=request.user,
        action=AuditLog.Action.CREATE,
        model_name=Risk.__name__,
        object_id=risk.id,
        changes={
            'department': str(risk.department),
            'process': str(risk.process),
            'order': str(risk.order),
            'description': str(risk.description),
            'level': str(risk.level)
        }
    )

    risk.delete()

    # reorganiza a ordem dos riscos
    risks = Risk.objects.order_by('order')

    for index, risk in enumerate(risks, start=1):
        risk.order = index

    Risk.objects.bulk_update(risks, ['order'])

    messages.success(request, "Risco deletado com sucesso!")
    return redirect('list-risk')
