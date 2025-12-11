from rest_framework import serializers
from .partners_types_serializer import PartnersTypesSerializer
from .partners_status_serializer import PartnersStatusSerializer
from api.serializers.geolocation import CitiesSerializer, NationalitiesSerializer
from api.serializers.social_factors import GendersSerializer, RacesSerializer
from api.models.partners import Partners, PartnersTypes, PartnersStatus
from api.models.geolocation import Cities, Nationalities
from api.models.social_factors import Genders, Races
# ---------------------

#####################################################################################################################

# Serializer para o modelo Partners (Parceiros)
class PartnersSerializer(serializers.ModelSerializer):

    partner_type = PartnersTypesSerializer(read_only=True)
    partner_type_id = serializers.PrimaryKeyRelatedField(
        queryset=PartnersTypes.objects.all(), source='partner_type', write_only=True
    )

    partner_status = PartnersStatusSerializer(read_only=True)
    partner_status_id = serializers.PrimaryKeyRelatedField(
        queryset=PartnersStatus.objects.all(), source='partner_status', write_only=True
    )

    city = CitiesSerializer(read_only=True)
    city_id = serializers.PrimaryKeyRelatedField(
        queryset=Cities.objects.all(), source='city', write_only=True
    )

    gender = GendersSerializer(read_only=True)
    gender_id = serializers.PrimaryKeyRelatedField(
        queryset=Genders.objects.all(), source='gender', write_only=True
    )

    nationality = NationalitiesSerializer(read_only=True)
    nationality_id = serializers.PrimaryKeyRelatedField(
        queryset=Nationalities.objects.all(), source='nationality', write_only=True
    )

    race = RacesSerializer(read_only=True)
    race_id = serializers.PrimaryKeyRelatedField(
        queryset=Races.objects.all(), source='race', write_only=True
    )

    class Meta:
        model = Partners
        fields = [
            'id', 'name', 'date_of_birth', 'cpf', 'cnpj', 'rg',
            'email', 'landline_phone',  'mobile_phone', 'cep',
            'street', 'number', 'complement', 'neighborhood',
            'city', 'city_id', 'gender', 'gender_id', 'nationality', 'nationality_id',
            'partner_status', 'partner_status_id', 'partner_type', 'partner_type_id', 'race', 'race_id'
        ]
# ---------------------

#####################################################################################################################

# ---------------------
# Serializer para atualização parcial de Partners (Parceiros)
class PartnersSerializerUpdate(serializers.ModelSerializer):

    partner_type = PartnersTypesSerializer(read_only=True)
    partner_type_id = serializers.PrimaryKeyRelatedField(
        queryset=PartnersTypes.objects.all(), source='partner_type', write_only=True
    )

    partner_status = PartnersStatusSerializer(read_only=True)
    partner_status_id = serializers.PrimaryKeyRelatedField(
        queryset=PartnersStatus.objects.all(), source='partner_status', write_only=True
    )

    city_id = serializers.PrimaryKeyRelatedField(
        queryset=Cities.objects.all(), source='city', write_only=True
    )
    gender_id = serializers.PrimaryKeyRelatedField(
        queryset=Genders.objects.all(), source='gender', write_only=True
    )
    nationality_id = serializers.PrimaryKeyRelatedField(
        queryset=Nationalities.objects.all(), source='nationality', write_only=True
    )
    race_id = serializers.PrimaryKeyRelatedField(
        queryset=Races.objects.all(), source='race', write_only=True
    )

    class Meta:
        model = Partners
        fields = [
            'id', 'name', 'date_of_birth', 'cpf', 'cnpj', 'rg',
            'email', 'landline_phone',  'mobile_phone', 'cep',
            'street', 'number', 'complement', 'neighborhood',
            'city', 'city_id', 'gender', 'gender_id', 'nationality', 'nationality_id',
            'partner_status', 'partner_status_id', 'partner_type', 'partner_type_id', 'race', 'race_id'
        ]

        # Campos que não são obrigatórios na atualização parcial
        extra_kwargs = {
            "name": {"required": False},
            "date_of_birth": {"required": False},
            "cpf": {"required": False},
            "cnpj": {"required": False},
            "rg": {"required": False},
            "email": {"required": False},
            "landline_phone": {"required": False},
            "mobile_phone": {"required": False},
            "cep": {"required": False},
            "street": {"required": False},
            "number": {"required": False},
            "complement": {"required": False},
            "neighborhood": {"required": False},
            "city": {"required": False},
            "gender": {"required": False},
            "nationality": {"required": False},
            "partner_status": {"required": False},
            "partner_type": {"required": False},
            "race": {"required": False},
        }
# ---------------------