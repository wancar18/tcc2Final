# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.partners import AdmissionsStatus
# ---------------------

#####################################################################################################################

# Serializer para o modelo AdmissionsStatus
class AdmissionsStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionsStatus
        fields = ['id', 'status']
# ---------------------
