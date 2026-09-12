from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse

# models
from ..models import Organization


@login_required
def general_vision(request: HttpRequest) -> HttpResponse:
    """Visão geral dos setores/seções, processos e membros"""

    org = get_object_or_404(Organization)

    context = {
        'org': org,
    }

    return render(request, 'manager/general_vision.html', context)
