# ---------------------
# Importações necessárias para formulários Django e o modelo MaritalStatus
from django import forms
from api.models.social_factors import MaritalStatus
# ---------------------

#####################################################################################################################
# Formulário para informações de Estado Civil
class MaritalStatusForm(forms.ModelForm):
    """
    Formulário para registrar e editar estados civis disponíveis no sistema.
    """
    class Meta:
        model = MaritalStatus
        # Campos editáveis pelo usuário
        fields = ['status']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'status': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ex: Solteiro, Casado, Divorciado, Viúvo'}
            ),
        }

        # Rótulos amigáveis para o campo
        labels = {
            'status': 'Estado Civil',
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
