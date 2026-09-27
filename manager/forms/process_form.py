from django import forms
from ..models import Process, Department, Member


class ProcessForm(forms.ModelForm):
    """Form para adicionar Processo"""

    class Meta:
        model = Process
        fields = [
            'name',
            'owner',
            'description'
        ]

        labels = {
            'name': "Nome",
            'description': "Descrição",
            'owner': "Gestor"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome do processo"
                }
            ),

            'owner': forms.Select(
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

        self.fields['owner'].empty_label = "selecione o gestor"

        if user:
            department = Department.objects.filter(
                manager=user
            ).first()

            if department:
                self.fields['owner'].queryset = Member.objects.filter(
                    department=department,
                    is_active=True
                )

            else:
                self.fields['owner'].queryset = Member.objects.none()
