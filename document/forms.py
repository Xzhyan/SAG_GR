from django import forms


class RelatoryForm(forms.Form):
    """Form de relatórios"""

    department = forms.BooleanField(
        label="Seção",
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                'class': "form-check-input size-6"
            }
        )
    )

    members = forms.BooleanField(
        label="Membros",
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                'class': "form-check-input size-6"
            }
        )
    )

    processes = forms.BooleanField(
        label="Processos",
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                'class': "form-check-input size-6"
            }
        )
    )

    steps = forms.BooleanField(
        label="Etapas",
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                'class': "form-check-input size-6"
            }
        )
    )

    # risks = forms.BooleanField(
    #     label="Riscos",
    #     required=False,
    #     widget=forms.CheckboxInput(
    #         attrs={
    #             'class': "form-check-input size-6"
    #         }
    #     )
    # )

    # member = forms.CharField(
    #     label="Membro",
    #     required=False,
    #     widget=forms.TextInput(
    #         attrs={
    #             'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
    #             'placeholder': "nome do membro..."
    #         }
    #     )
    # )
