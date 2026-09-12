from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse

# models
from ..models import Member, Department

# forms
from ..forms.member_form import MemberForm


def list_member(request: HttpRequest) -> HttpResponse:
    """Tela que lista os membros"""

    members = Member.objects.filter(department__manager=request.user)

    context = {
        'members': members
    }

    return render(request, 'members/list.html', context)


def create_member(request: HttpRequest) -> HttpResponse:
    """Tela para criar membro"""

    deparment = get_object_or_404(Department, manager=request.user)

    if request.method == 'POST':
        form = MemberForm(request.POST)

        if form.is_valid():
            member = form.save(commit=False)

            member.department = deparment
            member.save()

            return redirect('list-member')

    else:
        form = MemberForm()

    return render(request, 'members/create.html', {'form': form})


def update_member(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de editar membro"""

    member = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)

        if form.is_valid():
            form.save()

            return redirect('list-member')

    else:
        form = MemberForm(instance=member)

    context = {
        'form': form,
        'member': member
    }

    return render(request, 'members/update.html', context)


def delete_member(request: HttpRequest, id: int) -> HttpResponse:
    """Deleta o membro pelo id enviado"""

    member = get_object_or_404(Member, id=id)
    member.delete()

    return redirect('list-member')
