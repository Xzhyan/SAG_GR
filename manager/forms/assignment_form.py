from django import forms
from ..models import Assignment, Member, Department


class AssignmentForm(forms.ModelForm):
    """Form das atribuições"""

    class Meta:
        model = Assignment
        fields = [
            'name',
            'description',
            'member'
        ]

        labels = {
            'name': "Nome",
            'description': "Descrição",
            'member': "Membro"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Nome da atribuição..."
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': "w-full h-[80px] font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none",
                    'placeholder': "Descrição da atribuição..."
                }
            ),

            'member': forms.Select(
                attrs={
                    'class': "w-full font-normal bg-gray-200 hover:bg-gray-100 transition p-2 rounded-md shadow-md border border-gray-400 outline-none"
                }
            )
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['member'].empty_label = "selecione um membro"

        if user:
            department = Department.objects.filter(
                manager=user
            ).first()

            if department:
                self.fields['member'].queryset = Member.objects.filter(
                    department=department,
                    is_active=True
                )

            else:
                self.fields['member'].queryset = Member.objects.none()
