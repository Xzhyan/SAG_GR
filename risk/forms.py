from django import forms

# models
from .models import Risk
from manager.models import Department, Process


class RiskForm(forms.ModelForm):
    """Form para adicionar Risco"""

    pass

    class Meta:
        model = Risk
        fields = [
            'process',
            'objective',
            'inherent_risk',
            'source_risk',
            'vulnerability',
            'consequence',
            'preventive_control',
            'detection_control'
        ]

        labels = {
            'process': "Processo afetado",
            'objective': "Objetivo do Processo",
            'inherent_risk': "Descrição do Risco",
            'source_risk': "Fonte do Risco",
            'vulnerability': "Vulnerabilidade",
            'consequence': "Consequência",
            'preventive_control': "Controle Preventivo",
            'detection_control': "Controle de Detecção"
        }

        widgets = {
            'process': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'objective': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "etapa em que o risco acontece..."
                }
            ),

            'inherent_risk': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descrição do risco..."
                }
            ),

            'source_risk': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'vulnerability': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descrição do que pode causar esse risco..."
                }
            ),

            'consequence': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "qual a consequência se o risco acontecer"
                }
            ),

            'preventive_control': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "de que forma o risco pode ser evitado..."
                }
            ),

            'detection_control': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "oque pode ser feito para verificar se o risco pode acontecer"
                }
            ),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['process'].empty_label = "selecione um processo"
        self.fields['source_risk'].empty_label = "selecione uma fonte"

        if user:
            department = Department.objects.filter(
                manager=user
            ).first()

            if department:
                self.fields['process'].queryset = Process.objects.filter(
                    department=department
                )

            else:
                self.fields['process'].queryset = Process.objects.none()
