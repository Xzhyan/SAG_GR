from django.shortcuts import render

# models
from .models import Organization


def general_vision(request):
    """Visão geral dos setores/seções, processos e membros"""

    orgs = Organization.objects.all()

    context = {
        'orgs': orgs,
    }

    return render(request, 'manager/general_vision.html', context)


