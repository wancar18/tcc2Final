# ---------------------
# Importação dos módulos essenciais para a definição do modelo e tratamento de erros
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

################################################################################################################################################

# ---------------------
# Modelo PartnersTypes: define os tipos possíveis de parceiros.
# Campos:
# - type: string única para o tipo do parceiro.
# - created_at, updated_at, deleted_at: controle de timestamps.
# ---------------------
class PartnersTypes(models.Model):
    type = models.CharField(max_length=25, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.type

    class Meta:
        db_table = 'partners_types'
        