# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.occupations import Occupations
# ---------------------

#####################################################################################################################
# Formulário para informações de ocupações
class OccupationsForm(forms.ModelForm):
    """
    Formulário para registrar e editar os detalhes da admissão de um parceiro.
    """
    class Meta:
        model = Occupations
        # Lista completa de campos editáveis pelo usuário, correspondendo ao modelo.
        fields = [
            'occupation'
        ]

        # Widgets para customizar a aparência e o tipo dos campos no HTML.
        widgets = {
            'occupation': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ocupação'}),
        }

        # Rótulos amigáveis para cada campo do formulário.
        labels = {
            'occupation': 'Ocupação'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
    def clean_occupation(self):
        occupation = self.cleaned_data.get("occupation")

        if Occupations.objects.filter(occupation__iexact=occupation).exists():
            raise forms.ValidationError(
                f'Esta ocupação já está cadastrada!'
            )

        return occupation

#####################################################################################################################