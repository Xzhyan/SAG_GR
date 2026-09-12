from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse

# models
from ..models import Process

# forms
from ..forms.process_form import ProcessForm


@login_required
def list_process(request: HttpRequest) -> HttpResponse:
    """Tela que lista os processos do departamento para gerenciamento"""

    processes = Process.objects.filter(
        department__manager=request.user
    )

    context = {
        'processes': processes,
    }

    return render(request, 'process/list.html', context)


@login_required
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


@login_required
def update_process(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de editar o processo"""

    process = get_object_or_404(Process, id=id)

    if request.method == 'POST':
        form = ProcessForm(request.POST, instance=process)

        if form.is_valid():
            form.save()

            return redirect('list-process')

    else:
        form = ProcessForm(instance=process)

    context = {
        'form': form,
        'process': process
    }

    return render(request, 'process/update.html', context)


@login_required
def delete_process(request: HttpRequest, id: int) -> HttpResponse:
    """Deletar processo"""

    process = get_object_or_404(Process, id=id)
    process.delete()

    return redirect('list-process')
