from rest_framework import serializers
from api.models.geolocation import States

# ---------------------
# Serializer para o modelo States (Estados)
class StatesSerializer(serializers.ModelSerializer):
    class Meta:
        model = States
        fields = ['id', 'States', 'state']
# ---------------------