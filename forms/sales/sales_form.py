from django import forms
from api.models.sales.sales import Sales
from api.models.banks import PaymentsMethods
from api.models.sales import SalesStatus
from api.models.sales.sales import SalesItems
from api.models.products.products import Products
from api.models.batches import Batches

class SalesForm(forms.ModelForm):

    class Meta:
        model = Sales
        fields = [
            'payment_method',
            'sale_status',
            'sale_date',
            'observations',
        ]
        widgets = {
            'payment_method': forms.Select(attrs={'class': 'form-select'}),
            'sale_status': forms.Select(attrs={'class': 'form-select'}),
            'sale_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['payment_method'].queryset = PaymentsMethods.objects.filter(deleted_at__isnull=True).order_by('method')
        self.fields['sale_status'].queryset = SalesStatus.objects.filter(deleted_at__isnull=True).order_by('status')

class SalesItemsForm(forms.ModelForm):
    class Meta:
        model = SalesItems
        fields = ['product', 'batch', 'quantity']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'batch': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Products.objects.filter(deleted_at__isnull=True).order_by('product_name')
        self.fields['batch'].queryset = Batches.objects.filter(deleted_at__isnull=True).order_by('-id')

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        batch = cleaned_data.get('batch')
        quantity = cleaned_data.get('quantity')

        if batch and product and batch.product_id != product.id:
            self.add_error('batch', 'O lote selecionado não pertence ao produto.')

        if quantity and quantity <= 0:
            self.add_error('quantity', 'A quantidade deve ser maior que zero.')

        if batch and quantity and quantity > batch.current_quantity:
            self.add_error('quantity', f"A quantidade ({quantity}) excede o lote {batch.batch_number} disponível ({batch.current_quantity}).")

        return cleaned_data