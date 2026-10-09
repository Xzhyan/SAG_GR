from django import forms

# models
from .models import Risk
from manager.models import Department, Process


class RiskForm(forms.ModelForm):
    """Form para adicionar Risco"""

    class Meta:
        model = Risk
        fields = [
            'process',
            'objective',
            'inherent_risk',

            'source_risk',
            'vulnerability',
            'consequence',
            'probability_risk',
            'intensity_risk',

            'preventive_control',
            'detection_control',
            'contingency_plan',
            'probability_control',
            'intensity_control',

            'effectiveness_control',
            'effectiveness_detection',
            'probability_monitoring',
            'intensity_monitoring',
        ]

        labels = {
            'process': "Processo afetado",
            'objective': "Objetivo do Processo",
            'inherent_risk': "Descrição do Risco",

            'source_risk': "Fonte do Risco",
            'vulnerability': "Vulnerabilidade",
            'consequence': "Consequência",
            'probability_risk': "Probabilidade",
            'intensity_risk': "Intensidade",

            'preventive_control': "Controle Preventivo",
            'detection_control': "Controle de Detecção",
            'contingency_plan': "Plano de Contingência",
            'probability_control': "Probabilidade",
            'intensity_control': "Intensidade",

            'effectiveness_control': "Eficácia do Controle Preventivo",
            'effectiveness_detection': "Eficácia do Controle de Detecção e Plano de Contingência",
            'probability_monitoring': "Probabilidade",
            'intensity_monitoring': "Intensidade",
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

            'probability_risk': forms.NumberInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "1 a 5"
                }
            ),

            'intensity_risk': forms.NumberInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "1 a 5"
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
                    'placeholder': "oque pode ser feito para detectar o risco..."
                }
            ),

            'contingency_plan': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "ação de resposta ao risco..."
                }
            ),

            'probability_control': forms.NumberInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "1 a 5"
                }
            ),

            'intensity_control': forms.NumberInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "1 a 5"
                }
            ),

            'effectiveness_control': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'effectiveness_detection': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            ),

            'probability_monitoring': forms.NumberInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "1 a 5"
                }
            ),

            'intensity_monitoring': forms.NumberInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "1 a 5"
                }
            ),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['process'].empty_label = "selecione um processo"
        self.fields['source_risk'].empty_label = "selecione uma fonte"
        for field in ['effectiveness_control', 'effectiveness_detection']:
            self.fields[field].choices = [
                ('', 'selecione uma opção'),
                *self.fields[field].choices[1:]
            ]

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
