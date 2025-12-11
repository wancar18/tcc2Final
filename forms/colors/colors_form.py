# ---------------------
# Importações necessárias para formulários Django e o modelo Colors
from django import forms
from api.models.partners import Colors
# ---------------------

#####################################################################################################################
# Formulário para informações de Cores
class ColorsForm(forms.ModelForm):
    """
    Formulário para registrar e editar cores disponíveis no sistema.
    """
    class Meta:
        model = Colors
        # Lista de campos editáveis pelo usuário
        fields = ['color']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'color': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nome da cor (ex: Azul, Vermelho)'}
            ),
        }

        # Rótulos amigáveis para cada campo do formulário
        labels = {
            'color': 'Nome da Cor',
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
