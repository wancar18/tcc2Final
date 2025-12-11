# ---------------------
# Importação dos módulos necessários para definição dos modelos e validações
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo EducationLevel representa os níveis de escolaridade
# Campos:
# - education_level: nome do nível de escolaridade, texto com até 50 caracteres
# O método __str__ retorna o nome do nível de escolaridade para melhor identificação
# ---------------------
class EducationLevels(models.Model):
    education_level = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return self.education_level

    class Meta:
        db_table = 'education_levels'
