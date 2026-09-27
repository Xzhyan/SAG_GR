from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse

# exceptions
from django.core.exceptions import PermissionDenied

# models
from ..models import Organization, Department


@login_required
def general_vision(request: HttpRequest) -> HttpResponse:
    """Visão geral dos setores/seções, processos e membros"""

    if not request.user.has_perm('manager.view_organization'):
        raise PermissionDenied()

    org = get_object_or_404(Organization)

    departments = Department.objects.all()

    context = {
        'org': org,
        'departments': departments
    }

    return render(request, 'manager/general_vision.html', context)
