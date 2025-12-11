from rest_framework import serializers
from api.models.products import Products, ProductsBrands, ProductsCategories
from api.models.colors.colors import Colors
from .colors import ColorSerializers

# ---------------------
# Serializer para categorias de produtos
class ProductsCategoriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductsCategories
        fields = ['id', 'categorie', 'created_at', 'updated_at', 'deleted_at']
# ---------------------

# ---------------------
# Serializer para marcas de produtos
class ProductsBrandsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductsBrands
        fields = ['id', 'brand', 'created_at', 'updated_at', 'deleted_at']
# ---------------------

# ---------------------
# Serializer para produtos
class ProductSerializers(serializers.ModelSerializer):
    # Relação com categoria do produto (read-only) e seu id para escrita
    categorie = ProductsCategoriesSerializer(read_only=True)
    categorie_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductsCategories.objects.all(), source='product_categorie', write_only=True
    )

    # Relação com marca do produto (read-only) e seu id para escrita
    product_brand = ProductsBrandsSerializer(read_only=True)
    product_brand_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductsBrands.objects.all(), source='product_brand', write_only=True
    )

    # Relação com cor (read-only) e seu id para escrita
    color = ColorSerializers(read_only=True)
    color_id = serializers.PrimaryKeyRelatedField(
        queryset=Colors.objects.all(), source='color', write_only=True
    )

    class Meta:
        model = Products
        fields = [
            'id', 'product_name', 'product_description', 'categorie', 'categorie_id', 'product_brand', 
            'product_brand_id', 'cost_price', 'selling_price', 'height', 'width', 'depth', 'weight', 'color',
            'color_id', 'note', 'created_at', 'updated_at', 'deleted_at'
        ]
# ---------------------