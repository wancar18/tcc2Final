from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from api.models.products.products import Products
from api.models.batches import Batches
from api.models.banks import PaymentsMethods
from api.models.sales import SalesStatus

# ---------------------
# Venda principal
# ---------------------
class Sales(models.Model):
    payment_method = models.ForeignKey(
        PaymentsMethods,
        on_delete=models.PROTECT,
        related_name='sales',
        verbose_name=_("Forma de Pagamento")
    )
    sale_status = models.ForeignKey(
        SalesStatus,
        on_delete=models.PROTECT,
        related_name='sales',
        verbose_name=_("Status da Venda")
    )
    observations = models.TextField(
        max_length=300,
        blank=True,
        null=True,
        verbose_name=_("Observações")
    )
    sale_date = models.DateTimeField(default=timezone.now, verbose_name=_("Data da Venda"))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'sales'
        verbose_name = _("Venda")
        verbose_name_plural = _("Vendas")
        ordering = ['-sale_date']

    def total_price(self):
        return sum(item.total_price() for item in self.items.all())

    def __str__(self):
        return f"Venda #{self.id}"

# ---------------------
# Itens da venda (produto + lote + quantidade)
# ---------------------
class SalesItems(models.Model):
    sale = models.ForeignKey(
        Sales,
        on_delete=models.CASCADE,
        related_name='items'
    )
    product = models.ForeignKey(
        Products,
        on_delete=models.PROTECT,
        related_name='sale_items'
    )
    batch = models.ForeignKey(
        Batches,
        on_delete=models.PROTECT,
        related_name='sale_items'
    )
    quantity = models.PositiveIntegerField(verbose_name=_("Quantidade"))

    class Meta:
        db_table = 'sales_items'

    def total_price(self):
        return self.product.selling_price * self.quantity

    def __str__(self):
        return f"{self.product.product_name} - Lote {self.batch.batch_number} ({self.quantity})"

