from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse

# models
from ..models import Member

# forms
from ..forms.member_form import MemberForm


def create_member(request: HttpRequest) -> HttpResponse:
    """Tela para criar membro"""

    if request.method == 'POST':
        form = MemberForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('department')

    else:
        form = MemberForm()

    return render(request, 'members/create.html', {'form': form})
