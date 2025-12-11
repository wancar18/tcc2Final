# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.banks import Banks
# ---------------------

#####################################################################################################################

# Serializer para o modelo Banks
class BanksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banks
        fields = ['id', 'corporate_reason', 'name', 'cnpj', 'active']
# ---------------------
