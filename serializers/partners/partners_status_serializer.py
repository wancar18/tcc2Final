# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.partners import PartnersStatus
# ---------------------

#####################################################################################################################

# Serializer para o modelo PartnersStatus
class PartnersStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = PartnersStatus
        fields = ['id', 'status']
# ---------------------
