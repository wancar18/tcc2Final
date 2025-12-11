# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.geolocation import Countries
# ---------------------

#####################################################################################################################

# Serializer para o modelo Countries (Países)
class CountriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Countries
        fields = [
            'id',
            'iso_alpha2',
            'phone_code',
            'country',
            'created_at',
            'updated_at',
            'deleted_at',
        ]
        read_only_fields = ['created_at', 'updated_at', 'deleted_at']
