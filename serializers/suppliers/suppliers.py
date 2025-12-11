from rest_framework import serializers
from api.models.suppliers import Suppliers ,SuppliersTypes, SuppliersStatus

# ---------------------
# Serializer para o modelo TypesSuppliers (Tipos de Fornecedores)
class TypesSuppliersSerializer(serializers.ModelSerializer):
    class Meta:
        model = SuppliersTypes
        fields = ['id', 'type', 'created_at', 'updated_at', 'deleted_at']
# ---------------------

# ---------------------
# Serializer para o modelo Suppliers (Fornecedores)
class SuppliersSerializer(serializers.ModelSerializer):
    supplier_type = TypesSuppliersSerializer(read_only=True)
    supplier_type_id = serializers.PrimaryKeyRelatedField(
        queryset=SuppliersTypes.objects.all(), source='supplier_type', write_only=True
    )

    # status = status.StatusSerializer(read_only=True)
    # status_id = serializers.PrimaryKeyRelatedField(
    #     queryset=SuppliersStatus.objects.all(), source='status', write_only=True
    # )


    class Meta:
        model = Suppliers
        fields = [
            'id', 'business_name', 'contact_name', 'contact_email', 'contact_phone', 'supplier_phone', 
            'supplier_email', 'street', 'complement', 'number', 'neighborhood', 'city',
            'cep', 'supplier_site', 'supplier_type', 'supplier_type_id', 'cnpj', 'state_registration',
            'bank', 'agency', 'bank_account', 'note', 'status', 'status_id', 'created_at', 'updated_at', 'deleted_at'
        ]
# ---------------------

# ---------------------
# Serializer para atualização parcial de Suppliers (Fornecedores)
class SuppliersSerializerUpdate(serializers.ModelSerializer):
    supplier_type = TypesSuppliersSerializer(read_only=True)
    supplier_type_id = serializers.PrimaryKeyRelatedField(
        queryset=SuppliersTypes.objects.all(), source='supplier_type', write_only=True
    )

    # status = status.StatusSerializer(read_only=True)
    # status_id = serializers.PrimaryKeyRelatedField(
    #     queryset=Status.objects.all(), source='status', write_only=True
    # )


    class Meta:
        model = Suppliers
        fields = [
            'id', 'business_name', 'contact_name', 'contact_email', 'contact_phone', 'supplier_phone', 
            'supplier_email', 'street', 'complement', 'number', 'neighborhood',
            'cep', 'supplier_site', 'supplier_type', 'supplier_type_id', 'cnpj', 'state_registration',
            'bank', 'agency', 'bank_account', 'note', 'status', 'status_id', 'created_at', 'updated_at', 'deleted_at'
        ]

        # Campos opcionais na atualização parcial
        extra_kwargs = {
            'business_name': {'required': False},
            'contact_name': {'required': False},
            'contact_email': {'required': False},
            'contact_phone': {'required': False},
            'supplier_phone': {'required': False},
            'supplier_email': {'required': False},
            'street': {'required': False},
            'complement': {'required': False},
            'number': {'required': False},
            'neighborhood': {'required': False},
            'city': {'required': False},
            'state': {'required': False},
            'cep': {'required': False},
            'supplier_type': {'required': False},
            'cnpj': {'required': False},
            'status': {'required': False},
        }
# ---------------------