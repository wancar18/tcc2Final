# ---------------------
# Importações necessárias para modelos Django, expressões regulares para validação,
# exceções de validação e tradução de mensagens.
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo PartnersServiceContracts: informações de contratos de serviços de parceiros.
# ---------------------
class PartnersServiceContracts(models.Model):

    contract_scope = models.TextField(max_length=255)
    start_date = models.DateField()
    estimated_end_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    obs = models.TextField(max_length=255)
    reason = models.TextField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    bank_account = models.ForeignKey('api.PartnersBanksAccounts', on_delete=models.PROTECT)
    partner = models.ForeignKey('api.Partners', on_delete=models.PROTECT)
    service_contract_status  = models.ForeignKey('api.ServiceContractsStatus', on_delete=models.PROTECT, default=1)

    class Meta:
        db_table = 'partners_service_contracts'

#####################################################################################################################
