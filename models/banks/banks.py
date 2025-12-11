# ---------------------
# Importação dos módulos essenciais para a definição do modelo e tratamento de erros
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Banks representa os bancos disponíveis no sistema
# ---------------------
class Banks(models.Model):
    code = models.TextField(max_length=10, unique=True)
    corporate_reason = models.TextField(max_length=255, unique=True)
    name = models.TextField(max_length=255, unique=True)
    cnpj = models.TextField(max_length=14, unique=True) 
    active = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'banks'