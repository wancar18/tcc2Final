# ---------------------
from rest_framework import generics
from api.models.suppliers import Suppliers
import api.serializers.suppliers as suppliers
from api.serializers.suppliers import SuppliersSerializerUpdate
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
# ---------------------

#####################################################################################################################

# ---------------------
# View para manipulação completa de fornecedores (Suppliers)
# Permite criação, atualização e deleção lógica de fornecedores.
# Requer autenticação.
# ---------------------
class SupplierView(generics.GenericAPIView):
    queryset = Suppliers.objects.all()
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = suppliers.SuppliersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, *args, **kwargs):
        supplier = self.get_object()
        serializer = SuppliersSerializerUpdate(supplier, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, *args, **kwargs):
        supplier = self.get_object()
        supplier.deleted_at = timezone.now()  # Soft delete
        supplier.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
# ---------------------
