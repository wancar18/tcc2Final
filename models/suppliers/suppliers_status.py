# ---------------------
# Importação dos módulos essenciais para a definição do modelo e tratamento de erros
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo SuppliersStatus:
# Representa status genéricos usados em diferentes contextos.
# Campos:
# - status: nome do status (único).
# - created_at, updated_at, deleted_at: controle temporal e para exclusão lógica.
# ---------------------
class SuppliersStatus(models.Model):
    status = models.CharField(max_length=25, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.status
    
    class Meta:
        db_table = 'suppliers_status'