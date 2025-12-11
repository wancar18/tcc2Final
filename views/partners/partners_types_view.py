# ---------------------
from rest_framework import generics
from api.serializers.partners import PartnersTypesSerializer
from api.models.partners import PartnersTypes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.utils import timezone
# ---------------------

#####################################################################################################################

class PartnersTypesView(generics.GenericAPIView):
    queryset = PartnersTypes.objects.all()
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return get_object_or_404(PartnersTypes, pk=self.kwargs.get('pk'))

    # ---------------------
    # GET - listar todos ou 1 item
    # ---------------------
    def get(self, request, *args, **kwargs):
        pk = kwargs.get('pk', None)

        # Buscar por id
        if pk is not None:
            partner_type = self.get_object()
            serializer = PartnersTypesSerializer(partner_type)
            return Response(serializer.data)

        # Lista geral
        partner_types = PartnersTypes.objects.all().order_by('id')
        serializer = PartnersTypesSerializer(partner_types, many=True)
        return Response(serializer.data)

       # ---------------------
    # POST - criar tipo de parceiro (com restauração caso exista deletado)
    # ---------------------
    def post(self, request, *args, **kwargs):
        data = request.data
        unique_field = "type"

        if unique_field not in data:
            return Response(
                {"detail": f"O campo '{unique_field}' é obrigatório."},
                status=status.HTTP_400_BAD_REQUEST
            )

        value = data[unique_field]

        # Buscar registros com o mesmo type (inclui soft-deletados)
        existing = PartnersTypes.objects.filter(type=value).first()

        # Caso exista e esteja SOFT-DELETADO → restaurar
        if existing and existing.deleted_at is not None:
            existing.deleted_at = None

            # Aplicar dados enviados na requisição
            serializer = PartnersTypesSerializer(
                existing,
                data=data,
                partial=True  # permite atualizar somente os campos enviados
            )

            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Caso exista e NÃO esteja deletado → impedir duplicidade
        if existing:
            return Response(
                {"detail": "Já existe um tipo de parceiro ativo com esse type."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Criar novo normalmente
        serializer = PartnersTypesSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    # ---------------------
    # PUT - atualizar tipo de parceiro
    # ---------------------
    def put(self, request, *args, **kwargs):
        partner_type = self.get_object()
        serializer = PartnersTypesSerializer(partner_type, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ---------------------
    # DELETE - soft delete
    # ---------------------
    def delete(self, request, *args, **kwargs):
        partner_type = self.get_object()
        partner_type.deleted_at = timezone.now()
        partner_type.save()

        return Response(
            {"detail": "Partner type deleted successfully."},
            status=status.HTTP_204_NO_CONTENT
        )
# ---------------------
