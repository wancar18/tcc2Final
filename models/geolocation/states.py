# ---------------------
# Importação dos módulos necessários para a definição dos modelos e validações
from django.db import models
from django.utils.translation import gettext_lazy as _
from .countries import Countries
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo States representa os estados
# Campos:
# - uf: sigla do estado, texto de 2 caracteres, pode ser nulo ou em branco
# - state: nome do estado, texto até 100 caracteres, único
# O método __str__ retorna o nome do estado junto com sua sigla entre parênteses
# Define o nome da tabela no banco como 'states'
# ---------------------
class States(models.Model):
    abbreviation = models.CharField(max_length=5, blank=True, null=True)
    state = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    country = models.ForeignKey(Countries, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.state} - ({self.uf})"
    
    class Meta:
        db_table = 'states'