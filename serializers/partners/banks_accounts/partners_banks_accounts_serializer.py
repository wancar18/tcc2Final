# ---------------------
# Importações necessárias para os serializers do Django
from rest_framework import serializers
from api.models.partners import Partners, PartnersBanksAccounts
from api.models.banks import BanksAccountsTypes, Banks
from api.serializers.partners import PartnersSerializer
from api.serializers.banks import BanksAccountsTypesSerializer, BanksSerializer
# ---------------------

#####################################################################################################################

# Serializer para o modelo PartnersBanksAccounts
class PartnersBanksAccountsSerializer(serializers.ModelSerializer):

    partner = PartnersSerializer(read_only=True)
    partner_id = serializers.PrimaryKeyRelatedField(
        queryset=Partners.objects.all(), source='partner', write_only=True
    )

    bank_account_type = BanksAccountsTypesSerializer(read_only=True)
    bank_account_type_id = serializers.PrimaryKeyRelatedField(
        queryset=BanksAccountsTypes.objects.all(), source='partner', write_only=True
    )

    bank = BanksSerializer(read_only=True)
    bank_id = serializers.PrimaryKeyRelatedField(
        queryset=Banks.objects.all(), source='partner', write_only=True
    )

    class Meta:
        model = PartnersBanksAccounts
        fields = ['id', 'bank_account', 'bank_agency', 'pix', 'active', 'bank_account_type', 'bank_account_type_id', 'bank', 'bank_id', 'partner', 'partner_id']
# ---------------------
