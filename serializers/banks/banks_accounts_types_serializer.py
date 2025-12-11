# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.banks import BanksAccountsTypes
# ---------------------

#####################################################################################################################

# Serializer para o modelo BanksAccountsTypes
class BanksAccountsTypesSerializer(serializers.ModelSerializer):
    class Meta:
        model = BanksAccountsTypes
        fields = ['id', 'account_type']
# ---------------------
