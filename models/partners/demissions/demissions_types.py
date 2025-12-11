# ---------------------
# Importações necessárias para criação dos modelos e validações.
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo DemissionsTypes:
# Tipos específicos para demissões de colaboradores.
# ---------------------
class DemissionsTypes(models.Model):
    type = models.CharField(max_length=80, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.type
    
    class Meta:
        db_table = 'demissions_types'
