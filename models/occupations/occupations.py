# ---------------------
# Importações necessárias para modelos Django, expressões regulares para validação,
# exceções de validação e tradução de mensagens.
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Occupations representa os cargos da organização
# Campos:
# - occupation: nome do cargo, texto com até 100 caracteres
# O método __str__ retorna o nome do nível de escolaridade para melhor identificação
# ---------------------
class Occupations(models.Model):
    occupation = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return self.occupation

    class Meta:
        db_table = 'occupations'
