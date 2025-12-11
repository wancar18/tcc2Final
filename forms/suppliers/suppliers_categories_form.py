# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.suppliers import SuppliersCategories
# ---------------------

#####################################################################################################################
# Formulário para informações de Categorias de Fornecedores
class SuppliersCategoriesForm(forms.ModelForm):
    """
    Formulário para registrar e editar detalhes das categorias de fornecedores.
    """
    class Meta:
        model = SuppliersCategories
        
        # Campos editáveis
        fields = ['category']

        # Aparência dos campos no HTML
        widgets = {
            'category': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Categoria'
            }),
        }

        # Rótulos amigáveis
        labels = {
            'category': 'Categoria'
        }

    def clean(self):
        cleaned_data = super().clean()
        category_value = cleaned_data.get('category')

        if not category_value:
            return cleaned_data

        # Obtém a instância atual (edição)
        instance = getattr(self, 'instance', None)

        # Busca categorias ativas com o mesmo nome
        qs = SuppliersCategories.objects.filter(
            category__iexact=category_value,
            deleted_at__isnull=True
        )

        # Se for edição, exclui a própria instância
        if instance and instance.pk:
            qs = qs.exclude(pk=instance.pk)

        # Se existir alguma categoria ativa com o mesmo nome → erro
        if qs.exists():
            self.add_error('category', 'Esta categoria já está cadastrada!')

        return cleaned_data

    def save(self, commit=True):
        obj = super().save(commit=False)
        if commit:
            obj.save()
        return obj
