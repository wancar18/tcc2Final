# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers

# ---------------------

#####################################################################################################################

# Serializer para o modelo EducationLevels
class EducationLevelsSerializer(serializers.ModelSerializer):
    class Meta:
        model = 'api.EducationLevels'
        fields = ['id', 'education_level']
# ---------------------
