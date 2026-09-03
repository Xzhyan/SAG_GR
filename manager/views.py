from django.shortcuts import render


def general_vision(request):
    """Visão geral dos setores/seções, processos e membros"""

    return render(request, 'manager/general_vision.html')


