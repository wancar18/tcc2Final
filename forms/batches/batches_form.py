# ---------------------
# Importações principais
# ---------------------
from django import forms
from api.models.products.products import Products
from api.models.suppliers.suppliers import Suppliers
from api.models.batches import Batches


# ---------------------
# Formulário de Lotes
# ---------------------
class BatchesForm(forms.ModelForm):
    class Meta:
        model = Batches
        fields = [
            'product',
            'supplier',
            'batch_number',
            'initial_quantity',
            'cost_price',
            'production_date',
            'expiry_date',
        ]
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'supplier': forms.Select(attrs={'class': 'form-select'}),
            'batch_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Número do lote'
            }),
            'initial_quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'placeholder': 'Quantidade inicial'
            }),
            'cost_price': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'placeholder': 'Preço de custo'
            }),
            'production_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }, format='%Y-%m-%d'),
            'expiry_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }, format='%Y-%m-%d'),
        }
        labels = {
            'product': 'Produto',
            'supplier': 'Fornecedor',
            'batch_number': 'Número do Lote',
            'initial_quantity': 'Quantidade Inicial',
            'cost_price': 'Preço de Custo',
            'production_date': 'Data de Produção',
            'expiry_date': 'Data de Validade',
        }

    # ... __init__ e clean() existentes ...

    # ------------------------------------------
    # Validação do campo initial_quantity
    # ------------------------------------------
    def clean_initial_quantity(self):
        qty = self.cleaned_data.get('initial_quantity')
        if qty is None or qty <= 0:
            raise forms.ValidationError("A quantidade deve ser maior que 0!")
        return qty

    # ------------------------------------------
    # Override de save — qtd final = qtd inicial no cadastro
    # ------------------------------------------
    def save(self, commit=True):
        batch = super().save(commit=False)
        if not self.instance.pk:
            batch.current_quantity = batch.initial_quantity
        if commit:
            batch.save()
        return batch
