# ---------------------
# Importação dos módulos necessários para a definição dos modelos e validações
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Cities representa as cidades
# Campos:
# - city: nome da cidade, texto até 100 caracteres
# - uf: chave estrangeira para o modelo States, com remoção em cascata (quando o estado for removido, as cidades relacionadas também serão)
# O método __str__ retorna o nome da cidade
# Define o nome da tabela no banco como 'cities'
# ---------------------
class Cities(models.Model):
    city = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    state= models.ForeignKey('api.States', on_delete=models.PROTECT)

    def __str__(self):
        return self.city
    
    class Meta:
        db_table = 'cities'
