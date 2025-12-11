# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.partners import PartnersTypes
# ---------------------

#####################################################################################################################

# Serializer para o modelo PartnersTypes (Tipos de Parceiros)
class PartnersTypesSerializer(serializers.ModelSerializer):
    class Meta:
        model = PartnersTypes
        fields = ['id', 'type','deleted_at']
# ---------------------
