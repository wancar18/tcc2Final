# ---------------------
# Importações necessárias para modelos Django, expressões regulares para validação,
# exceções de validação e tradução de mensagens.
from django.db import models
from django.utils.translation import gettext_lazy as _
# from api.models.suppliers import SuppliersBanksAccounts 

class SuppliersContracts(models.Model):
    start_date = models.DateField()
    estimated_end_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    contract_object = models.TextField(max_length=255)
    detailed_description = models.TextField(max_length=255)
    scope_of_work = models.TextField(max_length=255)
    service_location = models.TextField(max_length=255)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    billing_frequency = models.CharField(max_length=100)
    payment_term = models.CharField(max_length=50, help_text="Prazo acordado para pagamento (ex.: 30 dias).")
    late_payment_fees = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    supplier = models.ForeignKey('api.Suppliers', on_delete=models.PROTECT, default=1)
    supplier_contract_status  = models.ForeignKey('api.SuppliersContractsStatus', on_delete=models.PROTECT, default=1)
    payment_method  = models.ForeignKey('api.PaymentsMethods', on_delete=models.PROTECT, default=1)

    
    class Meta:
        db_table = 'suppliers_contracts'