# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.partners import ServiceContractsStatus
# ---------------------

#####################################################################################################################

# Serializer para o modelo ServiceContractsStatus
class ServiceContractsStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceContractsStatus
        fields = ['id', 'status']
# ---------------------
