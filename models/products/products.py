# ---------------------
# Importações básicas para modelos Django, validação, tradução, e importação dos Colors.
from django.db import models
from django.utils.translation import gettext_lazy as _
from api.models.colors import Colors
# ---------------------

################################################################################################################################################

# ---------------------
# Modelo ProductsCategories: categorias de produtos.
# Campos:
# - category: nome da categoria, único.
# - created_at, updated_at, deleted_at: timestamps para controle de criação, atualização e exclusão lógica.
# ---------------------
class ProductsCategories(models.Model):
    category = models.CharField(max_length=25)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.category

    class Meta:
        db_table = 'products_categories'

################################################################################################################################################

# ---------------------
# Modelo ProductsBrands: marcas dos produtos.
# Campos:
# - brand: nome da marca, único.
# - timestamps para controle (created_at, updated_at, deleted_at).
# ---------------------
class ProductsBrands(models.Model):
    brand = models.CharField(max_length=25)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.brand

    class Meta:
        db_table = 'products_brands'

################################################################################################################################################

# ---------------------
# Modelo Products: produtos cadastrados no sistema.
# Campos:
# - product_name: nome do produto.
# - product_description: descrição do produto.
# - category: ForeignKey para a categoria do produto.
# - product_brand: ForeignKey para a marca do produto.
# - cost_price: preço de custo.
# - selling_price: preço de venda.
# - height, width, depth, weight: dimensões e peso, opcionais.
# - color: ForeignKey para cor (opcional).
# - note: campo de texto para observações adicionais (opcional).
# - timestamps para controle (created_at, updated_at, deleted_at).
# ---------------------
class Products(models.Model):
    product_name = models.CharField(max_length=100)
    product_description = models.TextField(max_length=200)
    category  = models.ForeignKey(ProductsCategories, on_delete=models.CASCADE)
    product_brand = models.ForeignKey(ProductsBrands, on_delete=models.CASCADE)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    height = models.FloatField(null = True, blank = True)
    width = models.FloatField(null = True, blank = True)
    depth = models.FloatField(null = True, blank = True)
    weight = models.FloatField(null = True, blank = True)
    color = models.ForeignKey(Colors, on_delete=models.CASCADE, null = True, blank = True)
    note = models.TextField(max_length=500, null = True, blank = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'products'

    def __str__(self):
        return self.product_name

################################################################################################################################################
