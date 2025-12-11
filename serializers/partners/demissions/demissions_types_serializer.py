# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.partners import DemissionsTypes
# ---------------------

#####################################################################################################################

# Serializer para o modelo DemissionsTypes
class DemissionsTypesSerializer(serializers.ModelSerializer):
    class Meta:
        model = DemissionsTypes
        fields = ['id', 'type']
# ---------------------
