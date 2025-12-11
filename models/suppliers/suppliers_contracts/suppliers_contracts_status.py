# ---------------------
# Importações necessárias para criação dos modelos e validações.
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo ServiceContractsStatus:
# Status específicos para contratos de serviço.
# ---------------------
class SuppliersContractsStatus(models.Model):
    status = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.status
    
    class Meta:
        db_table = 'suppliers_contracts_status'
