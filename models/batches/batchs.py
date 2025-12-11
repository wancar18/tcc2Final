# ---------------------
# Importações principais
# ---------------------
from django.db import models
from django.utils import timezone

# ---------------------
# Model de Lote
# ---------------------
class Batches(models.Model):
    product = models.ForeignKey(
        'api.Products',
        on_delete=models.CASCADE,
    )
    supplier = models.ForeignKey(
        'api.Suppliers',  # Nome do modelo de fornecedor
        on_delete=models.CASCADE,
    )

    batch_number = models.CharField(max_length=50)

    # ---------------------
    # Quantidades
    # ---------------------
    initial_quantity = models.PositiveIntegerField()  # Quantidade cadastrada inicialmente
    current_quantity = models.PositiveIntegerField()  # Quantidade atualizada conforme movimentações

    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    production_date = models.DateField(default=timezone.now)
    expiry_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        # Se for um novo lote, copiar quantidade inicial para atual
        if not self.pk:
            self.current_quantity = self.initial_quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return self.batch_number

    class Meta:
        db_table = 'batches'
