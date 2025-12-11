# ---------------------
# Importação dos módulos necessários para definição dos modelos e validações
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Races representa as raças
# Campos:
# - race: nome da raça, texto com até 25 caracteres
# O método __str__ retorna o nome do nível de escolaridade para melhor identificação
# ---------------------
class Races(models.Model):
    race = models.CharField(max_length=25)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    def __str__(self):
        return self.race

    class Meta:
        db_table = 'races'
