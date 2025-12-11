# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.geolocation import Nationalities
# ---------------------

#####################################################################################################################

# Serializer para o modelo Countries (Países)
class NationalitiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Nationalities
        fields = ['id', 'nationality']
# ---------------------
