from django import forms
from ..models import Process, Department, Member, Assignment


class ProcessForm(forms.ModelForm):
    """Form para adicionar Processo"""

    class Meta:
        model = Process
        fields = [
            'name',
            'assignment',
            'description'
        ]

        labels = {
            'name': "Nome",
            'assignment': "Atribuição",
            'description': "Descrição"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome do processo"
                }
            ),

            'assignment': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descreva brevemente o processo... ex: Mapear todos os processos gerenciais da OM"
                }
            )
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['assignment'].empty_label = "selecione a atribuição"

        if user:
            department = Department.objects.filter(
                manager=user
            ).first()

            if department:
                self.fields['assignment'].queryset = Assignment.objects.filter(
                    department=department,
                    is_active=True
                )

            else:
                self.fields['owner'].queryset = Member.objects.none()
