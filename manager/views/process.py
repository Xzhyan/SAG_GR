from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse

# models
from ..models import Process

# forms
from ..forms.process_form import ProcessForm


def list_process(request: HttpRequest) -> HttpResponse:
    """Tela que lista os processos do departamento para gerenciamento"""

    processes = Process.objects.filter(
        department__manager=request.user
    )

    context = {
        'processes': processes,
    }

    return render(request, 'process/list.html', context)


def create_process(request: HttpRequest) -> HttpResponse:
    """Tela para criar novo processo"""

    if request.method == 'POST':
        form = ProcessForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('department')

    else:
        form = ProcessForm()

    return render(request, 'process/create.html', {'form': form})

