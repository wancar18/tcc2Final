# ---------------------
from rest_framework import generics
from api.serializers.partners import PartnersSerializer, PartnersSerializerUpdate
from api.models.partners import Partners
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django.shortcuts import get_object_or_404
# ---------------------

class PartnerView(generics.GenericAPIView):
    queryset = Partners.objects.all()
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return get_object_or_404(Partners, pk=self.kwargs.get('pk'))

    # ---------------------
    # GET - Lista geral ou item específico
    # ---------------------
    def get(self, request, *args, **kwargs):
        pk = kwargs.get('pk', None)

        # Buscar por id -----------------------------------
        if pk is not None:
            partner = self.get_object()
            serializer = PartnersSerializer(partner)
            return Response(serializer.data)

        # Lista geral --------------------------------------
        partners = Partners.objects.filter(deleted_at__isnull=True).order_by('id')
        serializer = PartnersSerializer(partners, many=True)
        return Response(serializer.data)

    # ---------------------
    # POST - Criar
    # ---------------------
    def post(self, request, *args, **kwargs):
        serializer = PartnersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ---------------------
    # PUT - Atualizar
    # ---------------------
    def put(self, request, *args, **kwargs):
        partner = self.get_object()
        serializer = PartnersSerializerUpdate(partner, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ---------------------
    # DELETE - Deleção lógica
    # ---------------------
    def delete(self, request, *args, **kwargs):
        partner = self.get_object()
        partner.deleted_at = timezone.now()
        partner.save()
        return Response({"detail": "Partner deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
