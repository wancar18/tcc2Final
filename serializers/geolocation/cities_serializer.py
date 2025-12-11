# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.geolocation import Cities, States
from .state_serializer import StatesSerializer
# ---------------------

#####################################################################################################################

# Serializer para o modelo Cities (Cidades)
class CitiesSerializer(serializers.ModelSerializer):

    state = StatesSerializer(read_only=True)
    state_id = serializers.PrimaryKeyRelatedField(
        queryset=States.objects.all(), source='state', write_only=True
    )

    class Meta:
        model = Cities
        fields = ['id', 'city', 'state', 'state_id']
# ---------------------
