# ---------------------
# Importações necessárias para formulários Django e o modelo Races
from django import forms
from api.models.social_factors import Races
# ---------------------

#####################################################################################################################
# Formulário para informações de Raças
class RacesForm(forms.ModelForm):
    """
    Formulário para registrar e editar as raças disponíveis no sistema.
    """
    class Meta:
        model = Races
        # Campos editáveis pelo usuário
        fields = ['race']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'race': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ex: Branca, Negra, Parda, Indígena, Amarela'}
            ),
        }

        # Rótulos amigáveis para o campo
        labels = {
            'race': 'Raça',
        }

    def __init__(self, *args, **kwargs):
        """
        Sobrescreve o inicializador para aplicar estilo consistente.
        """
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput):
                field.widget.attrs.update({'class': 'form-control form-control-lg'})
#####################################################################################################################
