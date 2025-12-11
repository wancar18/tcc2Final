# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from .countries_serializer import CountriesSerializer
from api.models.geolocation import Countries, States
# ---------------------

#####################################################################################################################

# Serializer para o modelo States (Estados)
class StatesSerializer(serializers.ModelSerializer):

    country = CountriesSerializer(read_only=True)
    country_id = serializers.PrimaryKeyRelatedField(
        queryset=Countries.objects.all(), source='country', write_only=True
    )

    class Meta:
        model = States
        fields = ['id', 'abbreviation', 'state', 'country', 'country_id']
