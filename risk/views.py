from django.shortcuts import render, get_object_or_404, get_list_or_404, redirect
from django.http import HttpRequest, HttpResponse
from django.contrib import messages

# models
from .models import Risk
from manager.models import Department, AuditLog

# forms
from .forms import RiskForm

def list_risk(request: HttpRequest) -> HttpResponse:
    """Tela que lista os riscos"""

    department = get_object_or_404(Department, manager=request.user)

    risks = Risk.objects.filter(department=department)

    if request.method == 'POST':
        form = RiskForm(request.POST)

        if form.is_valid():
            risk = form.save(commit=False)
            risk.department = department
            risk.order = risks.count() + 1
            risk.save()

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

            messages.success(request, "Risco adicionado com sucesso!")
            return redirect('list-risk')

        else:
            messages.error(request, "Erro ao adicionar risco!")

    else:
        form = RiskForm(user=request.user)

    context = {
        'form': form,
        'risks': risks,
    }

    return render(request, 'risk/list.html', context)


def update_risk(request: HttpRequest) -> HttpResponse:
    """Tela de atualizar o risco"""

    return render(request, 'risk/update.html')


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
