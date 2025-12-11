# ---------------------
# Importações necessárias para formulários Django e o modelo DemissionsTypes
from django import forms
from api.models.partners import DemissionsTypes
# ---------------------

#####################################################################################################################
# Formulário para informações de Tipos de Demissão
class DemissionsTypesForm(forms.ModelForm):
    """
    Formulário para registrar e editar os tipos de demissões de colaboradores.
    """
    class Meta:
        model = DemissionsTypes
        # Campos editáveis pelo usuário
        fields = ['type']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'type': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ex: Pedido de Demissão, Dispensa, Aposentadoria'}
            ),
        }

        # Rótulos amigáveis para o campo
        labels = {
            'type': 'Tipo de Demissão',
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
