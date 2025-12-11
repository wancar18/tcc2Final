# ---------------------
# Importações necessárias para formulários Django e o modelo EducationLevels
from django import forms
from api.models.social_factors import EducationLevels
# ---------------------

#####################################################################################################################
# Formulário para informações de Níveis de Escolaridade
class EducationLevelsForm(forms.ModelForm):
    """
    Formulário para registrar e editar os níveis de escolaridade disponíveis no sistema.
    """
    class Meta:
        model = EducationLevels
        # Campos editáveis pelo usuário
        fields = ['education_level']

        # Widgets para customizar a aparência e o tipo dos campos no HTML
        widgets = {
            'education_level': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ex: Ensino Médio, Graduação, Pós-Graduação'}
            ),
        }

        # Rótulos amigáveis para o campo
        labels = {
            'education_level': 'Nível de Escolaridade',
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
