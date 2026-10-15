from django import forms

# models
from .models import Risk, SourceRisk
from manager.models import ProcessStep


class RiskForm(forms.ModelForm):
    """Form para adicionar Risco"""

    class Meta:
        model = Risk
        fields = [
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
            'objective': "Objetivo do Processo",
            'inherent_risk': "Risco Inerente",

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
            'objective': forms.Select(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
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
            
    def __init__(self, *args, process_id=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['source_risk'].empty_label = "selecione uma fonte"

        # Ajustes no campo do objetive
        self.fields['objective'].empty_label = "selecione um objetivo"
        self.fields['objective'].label_from_instance = lambda obj: obj.description

        for field in ['effectiveness_control', 'effectiveness_detection']:
            self.fields[field].choices = [
                ('', 'selecione uma opção'),
                *self.fields[field].choices[1:]
            ]

        # Filtro dos objetivos com base no process_id
        if process_id:
            self.fields['objective'].queryset = ProcessStep.objects.filter(
                process=process_id
            )

        else:
            self.fields['objective'].queryset = ProcessStep.objects.none()


class SourceRiskForm(forms.ModelForm):
    """Form para adicionar fonte de risco"""

    class Meta:
        model = SourceRisk
        fields = [
            'name',
            'description'
        ]

        labels = {
            'name': "Nome",
            'description': "Descrição"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "nome da fonte de risco..."
                }
            ),

            'description': forms.TextInput(
                attrs={
                    'class': "w-full h-11 font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "descrição da fonte de risco..."
                }
            ),
        }
