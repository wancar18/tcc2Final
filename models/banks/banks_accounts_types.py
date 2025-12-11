# ---------------------
# Importação dos módulos essenciais para a definição do modelo e tratamento de erros
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo BanksAccountsTypes representa os tipos de contas bancárias disponíveis no sistema
# ---------------------
class BanksAccountsTypes (models.Model):
    account_type = models.TextField(max_length=20, unique=True
                                    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.account_type

    class Meta:
        db_table = 'banks_accounts_types'