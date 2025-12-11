# ---------------------
# Importação dos módulos necessários para a definição dos modelos e validações
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Countries representa os países
# Campos:
# - country: nome do país, texto com até 100 caracteres e único
# - country_code: código do país, texto até 10 caracteres, também único
# O método __str__ retorna o nome do país junto com o código entre parênteses para facilitar identificação
# Define o nome da tabela no banco como 'countries'
# ---------------------
class Countries(models.Model):
    
    iso_alpha2 = models.TextField(max_length=2, unique=True)
    phone_code = models.CharField(max_length=10)
    country = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.country} - ({self.country_code})"
    
    class Meta:
        db_table = 'countries'