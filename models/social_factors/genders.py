# ---------------------
# Importação dos módulos essenciais para a definição do modelo e tratamento de erros
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Genders representa os gêneros disponíveis no sistema
# Campos:
# - gender: nome do gênero (ex: Masculino, Feminino, Outro), texto com até 50 caracteres
# O método __str__ retorna o nome do gênero para facilitar a identificação nas interfaces administrativas e outras visualizações
# ---------------------
class Genders(models.Model):
    gender = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.gender

    class Meta:
        db_table = 'genders'
