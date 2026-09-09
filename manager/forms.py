from django import forms
from .models import (
    Member,
    Process,
    ProcessStep
)


class MemberForm(forms.ModelForm):
    """Form para adicionar Membro"""

    class Meta:
        model = Member
        fields = [
            'role',
            'name',
            'department',
            'function'
        ]

        labels = {
            'role': "Graduação/Cargo",
            'name': "Nome",
            'department': "Seção/Departamento",
            'function': "Função"
        }

        widgets = {
            'role': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'name': forms.TextInput(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "nome do membro"
                }
            ),

            'department': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'function': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            )
        }

    def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

            self.fields['role'].empty_label = "selecione uma graduação/cargo"
            self.fields['department'].empty_label = "selecione uma seção/departamento"
            self.fields['function'].empty_label = "selecione um gestor"


class ProcessFrom(forms.ModelForm):
    """Form para adicionar Processo"""

    class Meta:
        model = Process
        fields = [
            'name',
            'department',
            'owner',
            'description'
        ]

        labels = {
            'name': "Nome",
            'department': "Seção/Departamento",
            'description': "Descrição",
            'owner': "Gestor"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "nome do processo"
                }
            ),

            'department': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'owner': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full text-md font-normal h-40 bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "descreva o processo"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['department'].empty_label = "selecione um departamento"
        self.fields['owner'].empty_label = "selecione um gestor"


class StepForm(forms.ModelForm):
    """Form de etapa do processo"""

    class Meta:
        model = ProcessStep
        fields = [
            'order',
            'description',
            'department_involved',
            'external_department',
        ]

        labels = {
            'order': "Ordem",
            'description': "Descrição",
            'department_involved': "Seção/Departamento envolvido",
            'external_department': "Organização externa envolvida",
        }

        widgets = {
            'order': forms.NumberInput(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "ordem númerica sequêncial das etapas"
                }
            ),
             
            'description': forms.Textarea(
                attrs={
                    'class': "w-full text-md font-normal h-40 bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "descreva como essa etapa é feita"
                }
            ),

            'department_involved': forms.Select(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md"
                }
            ),

            'external_department': forms.TextInput(
                attrs={
                    'class': "w-full text-md font-normal bg-gray-400 p-2 rounded-md shadow-md",
                    'placeholder': "nome de organização ou OM externa envolvida"
                }
            )
        }
