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
                    'class': "w-full p-2 h-10 text-md font-normal bg-gray-400 rounded-md shadow-md",
                    'placeholder': "nome do processo"
                }
            ),

            'owner': forms.Select(
                attrs={
                    'class': "w-full p-2 h-10 text-md font-normal bg-gray-400 rounded-md shadow-md"
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full p-2 h-10 text-md font-normal bg-gray-400 rounded-md shadow-md",
                    'placeholder': "descreva o processo..."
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
