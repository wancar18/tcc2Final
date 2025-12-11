# ---------------------
# Importações necessárias para criação de serializers no Django REST Framework
# e para utilização de serializers aninhados.
from rest_framework import serializers
from api.models.partners import PartnersAdmissions, PartnersDemissions, DemissionsStatus, DemissionsTypes
from api.serializers.partners import PartnersAdmissionsSerializer, DemissionsStatusSerializer, DemissionsTypesSerializer
# ---------------------

#####################################################################################################################

# ---------------------
# Serializer para o modelo PartnersDemissions.
# Inclui serializers aninhados para os relacionamentos ForeignKey.
# ---------------------
class PartnersDemissionsSerializer(serializers.ModelSerializer):
    admission = PartnersAdmissionsSerializer(read_only=True)
    admission_id = serializers.PrimaryKeyRelatedField(
        queryset=PartnersAdmissions.objects.all(), source='admission', write_only=True
    )

    demission_status = DemissionsStatusSerializer(read_only=True)
    demission_status_id = serializers.PrimaryKeyRelatedField(
        queryset=DemissionsStatus.objects.all(), source='demission_status', write_only=True
    )

    demission_type = DemissionsTypesSerializer(read_only=True)
    demission_type_id = serializers.PrimaryKeyRelatedField(
        queryset=DemissionsTypes.objects.all(), source='demission_type', write_only=True
    )

    class Meta:
        model = PartnersDemissions
        fields = [
            'id', 'notice_date', 'demission_date', 'demission_reason',
            'note', 'exit_medical_exam', 'created_at', 'updated_at', 'deleted_at',
            'admission', 'admission_id',
            'demission_status', 'demission_status_id',
            'demission_type', 'demission_type_id'
        ]
# ---------------------
