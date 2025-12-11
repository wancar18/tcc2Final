# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.suppliers import SuppliersContracts
# ---------------------

#####################################################################################################################
# Formulário para Contratos de Fornecedores
class SuppliersContractsForm(forms.ModelForm):
    """
    Formulário para registrar e editar contratos de fornecedores.
    """
    class Meta:
        model = SuppliersContracts
        fields = [
            # Datas
            'start_date', 'estimated_end_date', 'end_date',

            # Descrições
            'contract_object', 'detailed_description', 'scope_of_work', 'service_location',

            # Valores
            'unit_price', 'total_price',

            # Informações de Pagamento
            'billing_frequency', 'payment_term', 'late_payment_fees',
            'payment_method',
        ]

        # ---------------------
        # Widgets
        # ---------------------
        widgets = {
            # Datas
            'start_date': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'},format='%Y-%m-%d'),
            'estimated_end_date': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'},format='%Y-%m-%d'),
            'end_date': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'},format='%Y-%m-%d'),

            # Descrições
            'contract_object': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'detailed_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'scope_of_work': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'service_location': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),

            # Valores
            'unit_price': forms.NumberInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'R$ 0,00'}),
            'total_price': forms.NumberInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'R$ 0,00'}),

            # Informações de Pagamento
            'billing_frequency': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'payment_term': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'late_payment_fees': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

        # ---------------------
        # Labels
        # ---------------------
        labels = {
            'start_date': 'Data de Início',
            'estimated_end_date': 'Data Estimada de Término',
            'end_date': 'Data de Término Efetivo',

            'contract_object': 'Objeto do Contrato',
            'detailed_description': 'Descrição Detalhada',
            'scope_of_work': 'Escopo do Serviço / Entregáveis',
            'service_location': 'Local da Prestação do Serviço',

            'unit_price': 'Preço Unitário',
            'total_price': 'Preço Total',

            'billing_frequency': 'Frequência de Faturamento',
            'payment_term': 'Prazo de Pagamento',
            'late_payment_fees': 'Multas por Atraso',

            'payment_method': 'Método de Pagamento',
        }

    # ---------------------
    # __init__ com estilização para ForeignKeys
    # ---------------------
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        foreign_key_fields = ['supplier','payment_method', 'supplier_contract_status']

        for field_name in foreign_key_fields:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({'class': 'form-select form-control-lg'})
    
    def clean(self):
        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        estimated_end_date = cleaned_data.get('estimated_end_date')

        # Só valida se ambos estiverem preenchidos
        if start_date and estimated_end_date and start_date > estimated_end_date:
            self.add_error(
                'estimated_end_date',
                'A data prevista de término não pode ser anterior à data de início do contrato!'
            )
        
        return cleaned_data
