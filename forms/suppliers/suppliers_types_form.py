from django import forms
from api.models.suppliers import SuppliersTypes

class SuppliersTypesForm(forms.ModelForm):
    """
    Formulário para registrar e editar os tipos de fornecedores.
    """

    class Meta:
        model = SuppliersTypes
        fields = ['type']
        widgets = {
            'type': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Tipo de fornecedor'
            }),
        }
        labels = {
            'type': 'Tipo',
        }

    def clean(self):
        cleaned_data = super().clean()
        type_value = cleaned_data.get('type')

        if not type_value:
            return cleaned_data

        # Obtém a instância atual (edição)
        instance = getattr(self, 'instance', None)

        # Busca tipos ativos com o mesmo nome
        qs = SuppliersTypes.objects.filter(
            type__iexact=type_value,
            deleted_at__isnull=True
        )

        # Se for edição, exclui a própria instância
        if instance and instance.pk:
            qs = qs.exclude(pk=instance.pk)

        # Se existir algum tipo ativo com o mesmo nome → erro
        if qs.exists():
            self.add_error('type', 'Este tipo de fornecedor já está cadastrado.')

        return cleaned_data

    def save(self, commit=True):
        obj = super().save(commit=False)
        if commit:
            obj.save()
        return obj
