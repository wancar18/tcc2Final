# ---------------------
# Importação dos módulos necessários para definição dos modelos e validações
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

################################################################################################################################################

# ---------------------
# Modelo Colors representa a tabela de cores no banco de dados
# Campos:
# - color: nome da cor, texto com no máximo 25 caracteres e único no banco
# - created_at: data e hora da criação do registro, preenchido automaticamente na criação
# - updated_at: data e hora da última atualização do registro, atualizado automaticamente
# - deleted_at: data e hora da exclusão lógica do registro, pode ser nulo ou em branco
# 
# O método __str__ retorna o nome da cor para facilitar a visualização do objeto em interfaces administrativas e logs
# A classe Meta define o nome da tabela no banco como 'colors'
# ---------------------
class Colors(models.Model):
    color = models.CharField(max_length=25, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.color
    
    class Meta:
        db_table = 'colors'

################################################################################################################################################
