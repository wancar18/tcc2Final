# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.occupations import Occupations
# ---------------------

#####################################################################################################################

# Serializer para o modelo Occupations
class OccupationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Occupations
        fields = ['id', 'occupation', 'created_at', 'updated_at', 'deleted_at']
# ---------------------
