from rest_framework import serializers
from api.models.colors import Colors

# ---------------------
# Serializer para cores
class ColorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Colors
        fields = ['id', 'color', 'created_at', 'updated_at', 'deleted_at']
# ---------------------
