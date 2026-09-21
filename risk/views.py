from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def list_risk(request: HttpRequest) -> HttpResponse:
    """Tela que lista os riscos"""

    return render(request, 'risk/list.html')

