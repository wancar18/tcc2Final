# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.partners import Banks
# ---------------------

#####################################################################################################################
# Formulário para informações de Bancos
class BanksForm(forms.ModelForm):
    """
    Formulário para registrar e editar os detalhes dos bancos disponíveis no sistema.
    """
    class Meta:
        model = Banks
        # Lista de campos editáveis pelo usuário
        fields = [
            'code', 'corporate_reason', 'name', 'cnpj', 'active'
        ]

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Código do Banco'}),
            'corporate_reason': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Razão Social'}),
            'name': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nome Fantasia'}),
            'cnpj': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CNPJ do Banco'}),

            # Campo Booleano renderizado como <select> para clareza (Sim/Não)
            'active': forms.Select(choices=[(True, 'Ativo'), (False, 'Inativo')], attrs={'class': 'form-select form-control-lg'}),
        }

        # Rótulos amigáveis para cada campo do formulário
        labels = {
            'code': 'Código',
            'corporate_reason': 'Razão Social',
            'name': 'Nome Fantasia',
            'cnpj': 'CNPJ',
            'active': 'Banco está ativo?',
        }

    def __init__(self, *args, **kwargs):
        """
        Sobrescreve o inicializador para aplicar estilos consistentes
        aos campos do formulário.
        """
        super().__init__(*args, **kwargs)
        # Todos os campos de texto já recebem classes via widgets, mas reforçamos caso precise
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput):
                field.widget.attrs.update({'class': 'form-control form-control-lg'})
#####################################################################################################################
