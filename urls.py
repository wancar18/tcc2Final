# ---------------------
from django.urls import path
from api.views.partners import PartnersTypesView, PartnerView
from api.views.suppliers import SupplierView, TypeSupplierView

# Define o namespace do app para uso em templates e reverse URLs
app_name = 'api'
# ---------------------

urlpatterns = [
    # ---------------------
    # URLs para manipulação de Tipos de Parceiros (TypesPartners)
    # - 'type-partner/' mapeia para criação via POST
    # - 'type-partner/<pk>/' mapeia para operações detalhadas (PUT, DELETE) no objeto identificado por pk
    path('type-partner/', PartnersTypesView.as_view(), name='type-partner-set'),
    path('type-partner/<int:pk>/', PartnersTypesView.as_view(), name='type-partner-detail'),
    path('type-partner/<int:pk>/delete', PartnersTypesView.as_view(), name='type-partner-delete'),
    # ---------------------

    # ---------------------
    # URLs para manipulação de Parceiros (Partners)
    # - 'partner/' para criação de parceiro
    # - 'partner/<pk>/' para atualizar, deletar ou buscar um parceiro específico
    path('partner/', PartnerView.as_view(), name='partner-set'),
    path('partner/<int:pk>/', PartnerView.as_view(), name='partner-detail'),
    # ---------------------

    # ---------------------
    # URLs para manipulação de Tipos de Fornecedor (TypesSuppliers)
    # - 'type-supplier/' para criação
    # - 'type-supplier/<pk>/' para operações em item específico
    path('type-supplier/', TypeSupplierView.as_view(), name='type-supplier-set'),
    path('type-supplier/<int:pk>/', TypeSupplierView.as_view(), name='type-supplier-detail'),
    # ---------------------

    # ---------------------
    # URLs para manipulação de Fornecedores (Suppliers)
    # - 'supplier/' para criar novo fornecedor
    # - 'supplier/<pk>/' para atualizar, deletar ou visualizar fornecedor específico
    path('supplier/', SupplierView.as_view(), name='supplier-set'),
    path('supplier/<int:pk>/', SupplierView.as_view(), name='supplier-detail'),
    # ---------------------
]
