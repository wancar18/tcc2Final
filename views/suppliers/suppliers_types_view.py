# ---------------------
from rest_framework import generics
from api.models.suppliers import SuppliersTypes
import api.serializers.suppliers as suppliers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
# ---------------------

#####################################################################################################################

# ---------------------
# View para manipulação dos tipos de fornecedores (TypesSuppliers)
# Permite criação (POST), atualização (PUT) e deleção lógica (DELETE).
# Usa get_object() para buscar instância em métodos PUT e DELETE.
# ---------------------
class TypeSupplierView(generics.GenericAPIView):
    queryset = SuppliersTypes.objects.all()
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = suppliers.TypesSuppliersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, *args, **kwargs):
        type_supplier = self.get_object()
        serializer = suppliers.TypesSuppliersSerializer(type_supplier, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, *args, **kwargs):
        type_supplier = self.get_object()
        type_supplier.deleted_at = timezone.now()  # Soft delete
        type_supplier.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
# ---------------------