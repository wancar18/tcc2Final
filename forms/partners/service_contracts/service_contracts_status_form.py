# ---------------------
# Importações necessárias para formulários Django e o modelo ServiceContractsStatus
from django import forms
from api.models.partners import ServiceContractsStatus
# ---------------------

#####################################################################################################################
# Formulário para informações de Status de Contratos de Serviço
class ServiceContractsStatusForm(forms.ModelForm):
    """
    Formulário para registrar e editar os status de contratos de serviço.
    """
    class Meta:
        model = ServiceContractsStatus
        # Campos editáveis pelo usuário
        fields = ['status']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'status': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ex: Ativo, Encerrado, Suspenso'}
            ),
        }

        # Rótulos amigáveis para o campo
        labels = {
            'status': 'Status do Contrato de Serviço',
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
