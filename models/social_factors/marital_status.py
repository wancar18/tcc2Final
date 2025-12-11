# ---------------------
# Importação dos módulos necessários para definição dos modelos e validações
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo MaritalStatus:
# Campos:
# - status: nome do estado civil (ex: Casado, Solteiro, Outro), texto com até 25 caracteres
# O método __str__ retorna o nome do estado civil para facilitar a identificação nas interfaces administrativas e outras visualizações
# ---------------------
class MaritalStatus(models.Model):
    status = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.status
    
    class Meta:
        db_table = 'marital_status'
