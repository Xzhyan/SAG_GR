from django import forms

# models
from .models import Risk
from manager.models import Department, Process


class RiskForm(forms.ModelForm):
    """Form para adicionar Risco"""

    pass

    # class Meta:
    #     model = Risk
    #     fields = [
    #         'process',
    #         'description',
    #         'level'
    #     ]

    #     labels = {
    #         'process': "Processo afetado",
    #         'description': "Descrição do risco",
    #         'level': "Nível do risco"
    #     }

    #     widgets = {
    #         'process': forms.Select(
    #             attrs={
    #                 'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
    #             }
    #         ),

    #         'description': forms.Textarea(
    #             attrs={
    #                 'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
    #                 'placeholder': "Descreva qual risco pode ocorrer nesse processo... Ex: Voltar documento por erros de digitação."
    #             }
    #         ),

    #         'level': forms.Select(
    #             attrs={
    #                 'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
    #             }
    #         )
    #     }

    # def __init__(self, *args, user=None, **kwargs):
    #     super().__init__(*args, **kwargs)

    #     self.fields['process'].empty_label = "selecione um processo"

    #     self.fields['level'].choices = [
    #         ('', "selecione um nível"),
    #         *list(self.fields['level'].choices)[1:],
    #     ]

    #     if user:
    #         department = Department.objects.filter(
    #             manager=user
    #         ).first()

    #         if department:
    #             self.fields['process'].queryset = Process.objects.filter(
    #                 department=department
    #             )

    #         else:
    #             self.fields['process'].queryset = Process.objects.none()
