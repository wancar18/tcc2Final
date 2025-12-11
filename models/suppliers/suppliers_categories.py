# ---------------------
# Importação dos módulos essenciais para a definição do modelo e tratamento de erros
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo SuppliersCategories:
# Representa as categorias usadas em diferentes contextos.
# Campos:
# - category: nome da categoria (único).
# - created_at, updated_at, deleted_at: controle temporal e para exclusão lógica.
# ---------------------
class SuppliersCategories(models.Model):
    category = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.category
    
    class Meta:
        db_table = 'suppliers_categories'