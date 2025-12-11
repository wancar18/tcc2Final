# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
# ---------------------

#####################################################################################################################

# Serializer para o modelo Races
class RacesSerializer(serializers.ModelSerializer):
    class Meta:
        model = 'api.Races'
        fields = ['id', 'race']
# ---------------------
