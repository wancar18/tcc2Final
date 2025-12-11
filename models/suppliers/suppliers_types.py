# ---------------------
# Importações necessárias para os modelos e validações.
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo SuppliersTypes:
# Define os tipos de fornecedores.
# Campos:
# - type: nome do tipo (único).
# - created_at, updated_at, deleted_at: controle temporal e exclusão lógica.
# ---------------------
class SuppliersTypes(models.Model):
    type = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.type

    class Meta:
        db_table = 'suppliers_types'