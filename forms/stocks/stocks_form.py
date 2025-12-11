# ---------------------
# Importações principais
# ---------------------
from django import forms
from api.models.products.products import Products
from api.models.batches import Batches
from api.models.stocks import Stocks

# ---------------------
# Formulário de Estoque
# ---------------------
class StocksForm(forms.ModelForm):

    class Meta:
        model = Stocks
        fields = [
            'product',
            'batches',
            'entry_date',
            'observations',
        ]

        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'batches': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'entry_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }, format='%Y-%m-%d'),
            'observations': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Observações sobre o estoque'
            }),
        }

        labels = {
            'product': 'Produto',
            'batches': 'Lotes',
            'entry_date': 'Data de Entrada',
            'observations': 'Observações',
        }

        error_messages = {
            'product': {
                'required': 'O campo "Produto" é obrigatório.'
            },
            'batches': {
                'required': 'Selecione pelo menos um lote para o estoque.'
            }
        }

    # ------------------------------------------
    # Inicialização — ordena selects e filtra lotes pelo produto
    # ------------------------------------------
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Products.objects.filter(deleted_at__isnull=True).order_by('product_name')
        # Se um produto já estiver selecionado, filtra os lotes correspondentes
        if 'product' in self.data:
            try:
                product_id = int(self.data.get('product'))
                self.fields['batches'].queryset = Batches.objects.filter(
                    product_id=product_id,
                    deleted_at__isnull=True
                ).order_by('batch_number')
            except (ValueError, TypeError):
                self.fields['batches'].queryset = Batches.objects.none()
        elif self.instance.pk:
            self.fields['batches'].queryset = self.instance.product.batchs_set.filter(deleted_at__isnull=True).order_by('batch_number')
        else:
            self.fields['batches'].queryset = Batches.objects.filter(deleted_at__isnull=True).order_by('batch_number')

    # ------------------------------------------
    # Validação personalizada
    # ------------------------------------------
    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        batches = cleaned_data.get('batches')

        if not product:
            self.add_error('product', 'Selecione um produto para o estoque.')
        if not batches or batches.count() == 0:
            self.add_error('batches', 'Selecione pelo menos um lote para o estoque.')

        return cleaned_data

    # ------------------------------------------
    # Override de save — mantém padrão de commit
    # ------------------------------------------
    def save(self, commit=True):
        stock = super().save(commit=False)
        if commit:
            stock.save()
            # Salva os lotes associados
            self.save_m2m()
        return stock
