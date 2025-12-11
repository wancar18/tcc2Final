# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
# ---------------------

#####################################################################################################################

# Serializer para o modelo Genders
class GendersSerializer(serializers.ModelSerializer):
    class Meta:
        model = 'api.Genders'
        fields = ['id', 'gender']
# ---------------------
