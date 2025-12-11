# ---------------------
# Importações necessárias para formulários Django e o modelo Genders
from django import forms
from api.models.social_factors import Genders
# ---------------------

#####################################################################################################################
# Formulário para informações de Gêneros
class GendersForm(forms.ModelForm):
    """
    Formulário para registrar e editar os gêneros disponíveis no sistema.
    """
    class Meta:
        model = Genders
        # Campos editáveis pelo usuário
        fields = ['gender']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'gender': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ex: Masculino, Feminino, Outro'}
            ),
        }

        # Rótulos amigáveis para o campo
        labels = {
            'gender': 'Gênero',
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
