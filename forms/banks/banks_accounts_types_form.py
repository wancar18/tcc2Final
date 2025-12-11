# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.banks import BanksAccountsTypes
# ---------------------

#####################################################################################################################
# Formulário para informações de Tipos de Contas Bancárias
class BanksAccountsTypesForm(forms.ModelForm):
    """
    Formulário para registrar e editar os tipos de contas bancárias disponíveis no sistema.
    """
    class Meta:
        model = BanksAccountsTypes
        # Lista de campos editáveis pelo usuário
        fields = ['account_type']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'account_type': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Tipo de Conta (ex: Corrente, Poupança)'}
            ),
        }

        # Rótulos amigáveis para cada campo do formulário
        labels = {
            'account_type': 'Tipo de Conta Bancária',
        }

    def __init__(self, *args, **kwargs):
        """
        Sobrescreve o inicializador para garantir consistência visual no formulário.
        """
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput):
                field.widget.attrs.update({'class': 'form-control form-control-lg'})
#####################################################################################################################
