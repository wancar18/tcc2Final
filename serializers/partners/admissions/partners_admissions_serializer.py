# ---------------------
# Importações necessárias para criação de serializers no Django REST Framework
# e para utilização de serializers aninhados.
from rest_framework import serializers
from api.serializers.partners import AdmissionsStatusSerializer, PartnersSerializer, PartnersBanksAccountsSerializer
from api.serializers.social_factors import EducationLevelsSerializer, MaritalStatusSerializer
from api.serializers.occupations import OccupationsSerializer
from api.models.partners import AdmissionsStatus, PartnersBanksAccounts, Partners, PartnersAdmissions
from api.models.social_factors import EducationLevels, MaritalStatus
from api.models.occupations import Occupations
# ---------------------

#####################################################################################################################

# ---------------------
# Serializer para o modelo PartnersAdmissions.
# Inclui serializers aninhados para os relacionamentos ForeignKey.
# ---------------------
class PartnersAdmissionsSerializer(serializers.ModelSerializer):

    admission_status = AdmissionsStatusSerializer(read_only=True)
    admission_status_id = serializers.PrimaryKeyRelatedField(
        queryset=AdmissionsStatus.objects.all(), source='admission_status', write_only=True
    )

    bank_account = PartnersBanksAccountsSerializer(read_only=True)
    bank_account_id = serializers.PrimaryKeyRelatedField(
        queryset=PartnersBanksAccounts.objects.all(), source='bank_account', write_only=True
    )

    education_level = EducationLevelsSerializer(read_only=True)
    education_level_id = serializers.PrimaryKeyRelatedField(
        queryset=EducationLevels.objects.all(), source='education_level', write_only=True
    )

    occupation = OccupationsSerializer(read_only=True)
    occupation_id = serializers.PrimaryKeyRelatedField(
        queryset=Occupations.objects.all(), source='occupation', write_only=True
    )

    marital_status = MaritalStatusSerializer(read_only=True)
    marital_status_id = serializers.PrimaryKeyRelatedField(
        queryset=MaritalStatus.objects.all(), source='marital_status', write_only=True
    )

    partner = PartnersSerializer(read_only=True)
    partner_id = serializers.PrimaryKeyRelatedField(
        queryset=Partners.objects.all(), source='partner', write_only=True
    )

    class Meta:
        model = PartnersAdmissions
        fields = [
            'id', 'admission_date', 'registrations', 'salary', 'ctps_number', 'pis',
            'father_alive', 'mother_alive', 'has_childre', 'dependents_data',
            'other_courses', 'has_disability', 'disability_description',
            'kinship', 'kinsman_data', 'first_job', 'medical_exam', 'obs', 'reason',
            'created_at', 'updated_at', 'deleted_at',
            'admission_status', 'admission_status_id',
            'bank_account', 'bank_account_id',
            'education_level', 'education_level_id',
            'occupation', 'occupation_id',
            'marital_status', 'marital_status_id',
            'partner', 'partner_id'
        ]
# ---------------------
