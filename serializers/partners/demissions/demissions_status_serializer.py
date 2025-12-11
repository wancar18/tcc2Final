# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.partners import DemissionsStatus
# ---------------------

#####################################################################################################################

# Serializer para o modelo DemissionsTypes
class DemissionsStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = DemissionsStatus
        fields = ['id', 'status']
# ---------------------
