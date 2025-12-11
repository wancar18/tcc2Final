# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
# ---------------------

#####################################################################################################################

# Serializer para o modelo EducationLevels
class MaritalStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = 'api.MaritalStatus'
        fields = ['id', 'marital_status']
# ---------------------
