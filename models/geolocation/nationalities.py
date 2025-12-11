# ---------------------
# Importação dos módulos necessários para definição do modelo, validação e tradução
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Nationalities representa as nacionalidades cadastradas no sistema.
# Campo:
# - nationality: nome da nacionalidade, texto com até 50 caracteres, deve ser único.
# O método __str__ deveria retornar o nome da nacionalidade, mas está retornando atributos inexistentes (state e uf),
# o que gerará erro. Deve ser corrigido para retornar self.nationality.
# A tabela no banco será nomeada como 'nationalities'.
# ---------------------
class Nationalities(models.Model):
    nationality = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    country = models.ForeignKey('api.Countries', on_delete=models.PROTECT)

    def __str__(self):
        return self.nationality

    class Meta:
        db_table = 'nationalities'


# ---------------------
# Modelo Naturalities representa as naturalidades cadastradas no sistema.
# Campo:
# - naturalness: nome da naturalidade, texto com até 50 caracteres, deve ser único.
# O método __str__ também está com erro semelhante, referenciando atributos inexistentes.
# Deve ser corrigido para retornar self.naturalness.
# A tabela no banco será nomeada como 'naturalness'.
# ---------------------
# class Naturalities(models.Model):
#     naturalness = models.CharField(max_length=50, unique=True)

#     def __str__(self):
#         # Correção sugerida: return self.naturalness
#         return f"{self.state} - ({self.uf})"  # ERRO AQUI!

#     class Meta:
#         db_table = 'naturalness'
