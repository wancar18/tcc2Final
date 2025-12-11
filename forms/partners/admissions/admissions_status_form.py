# ---------------------
# Importações necessárias para formulários Django e o modelo AdmissionsStatus
from django import forms
from api.models.partners import AdmissionsStatus
# ---------------------

#####################################################################################################################
# Formulário para informações de Status de Admissão
class AdmissionsStatusForm(forms.ModelForm):
    """
    Formulário para registrar e editar os status de admissões de colaboradores.
    """
    class Meta:
        model = AdmissionsStatus
        # Campos editáveis pelo usuário
        fields = ['status']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'status': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ex: Ativo, Pendente, Rejeitado'}
            ),
        }

        # Rótulos amigáveis para o campo
        labels = {
            'status': 'Status da Admissão',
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
