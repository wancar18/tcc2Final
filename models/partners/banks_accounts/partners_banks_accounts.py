# ---------------------
# Importação dos módulos essenciais para a definição do modelo e tratamento de erros
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo PartnersBanksAccounts representa os as contas bancárias dos parceiros disponíveis no sistema
# ---------------------
class PartnersBanksAccounts (models.Model):
    bank_account = models.TextField(max_length=10)
    bank_agency = models.TextField(max_length=5)
    pix = models.TextField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    bank_account_type = models.ForeignKey('api.BanksAccountsTypes', on_delete=models.PROTECT)
    bank_account_status = models.ForeignKey('api.BanksAccountsStatus', on_delete=models.PROTECT, default=1)
    bank = models.ForeignKey('api.Banks', on_delete=models.PROTECT)
    partner = models.ForeignKey('api.Partners', on_delete=models.PROTECT)

    def __str__(self):
        return self.bank_account

    class Meta:
        db_table = 'partners_banks_accounts'