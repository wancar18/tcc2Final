# ---------------------
# Importações necessárias para criação de serializers no Django REST Framework
# e para utilização de serializers aninhados.
from rest_framework import serializers
from api.models.partners import PartnersBanksAccounts, Partners, ServiceContractsStatus, PartnersServiceContracts
from api.serializers.partners import PartnersBanksAccountsSerializer, PartnersSerializer
from .service_contracts_status_serializer import ServiceContractsStatusSerializer
# ---------------------

#####################################################################################################################

# ---------------------
# Serializer para o modelo PartnersServiceContracts.
# Inclui serializers aninhados para os relacionamentos ForeignKey.
# ---------------------
class PartnersServiceContractsSerializer(serializers.ModelSerializer):

    service_contract_status = ServiceContractsStatusSerializer(read_only=True)
    service_contract_status_id = serializers.PrimaryKeyRelatedField(
        queryset=ServiceContractsStatus.objects.all(), source='service_contract_status', write_only=True
    )

    bank_account = PartnersBanksAccountsSerializer(read_only=True)
    bank_account_id = serializers.PrimaryKeyRelatedField(
        queryset=PartnersBanksAccounts.objects.all(), source='bank_account', write_only=True
    )

    partner = PartnersSerializer(read_only=True)
    partner_id = serializers.PrimaryKeyRelatedField(
        queryset=Partners.objects.all(), source='partner', write_only=True
    )

    class Meta:
        model = PartnersServiceContracts
        fields = [
            'id', 'contract_scope', 'start_date', 'estimated_end_date', 'end_date',
            'value', 'obs', 'reason', 'created_at', 'updated_at', 'deleted_at',
            'service_contract_status', 'service_contract_status_id',
            'bank_account', 'bank_account_id',
            'partner', 'partner_id'
        ]
# ---------------------
