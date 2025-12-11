# ---------------------
# Importações necessárias para os modelos e validações.
from django.db import models
from django.utils import timezone
from api.models.batches import Batches
from api.models.products import Products
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Stock:
# Representa o estoque de produtos com múltiplos lotes associados.
# Campos:
# - product: FK para o produto do estoque.
# - batches: N para N com os lotes vinculados.
# - entry_date: data de entrada no estoque.
# - observations: observações adicionais.
# - created_at, updated_at, deleted_at: timestamps para controle de criação, alteração e exclusão lógica.
# ---------------------
class Stocks(models.Model):
    product = models.ForeignKey(Products, on_delete=models.PROTECT)
    batches = models.ManyToManyField(Batches)
    entry_date = models.DateField(default=timezone.now)
    observations = models.TextField(max_length=500, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    @property
    def quantity(self):
        """Soma a quantidade de todos os lotes vinculados ao estoque."""
        return sum(batch.quantity for batch in self.batches.all())

    def __str__(self):
        return f"{self.product.product_name} - {self.quantity} itens em estoque"

    class Meta:
        db_table = 'stocks'