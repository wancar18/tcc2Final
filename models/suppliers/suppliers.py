# ---------------------
# Importações necessárias para os modelos e validações.
from django.db import models
from django.utils.translation import gettext_lazy as _
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Suppliers:
# Representa os fornecedores.
# Campos:
# - business_name: razão social do fornecedor.
# - contact_name: nome do contato principal.
# - contact_email e contact_phone: contato do responsável.
# - supplier_phone e supplier_email: telefone e email gerais do fornecedor.
# - endereço completo: cep, país, estado, cidade, rua, número, complemento, bairro.
# - supplier_type: tipo do fornecedor (FK para TypesSuppliers).
# - cnpj e inscrição estadual: documentos fiscais.
# - note: observações adicionais.
# - status: FK para Status, indicando situação do fornecedor.
# - created_at, updated_at, deleted_at: timestamps para controle de criação, alteração e exclusão lógica.
# ---------------------
class Suppliers(models.Model):
    business_name = models.CharField(max_length=100)
    contact_name = models.CharField(max_length=100)
    contact_email = models.EmailField(max_length=100)
    contact_phone = models.CharField(max_length=11)
    supplier_phone = models.CharField(max_length=11)
    supplier_email = models.EmailField(max_length=100)
    cep = models.CharField(max_length=8)
    supplier_site = models.CharField(max_length=100, blank=True, null= True)
    street = models.CharField(max_length=100)
    number = models.CharField(max_length=5)
    complement = models.CharField(max_length=100)
    neighborhood  = models.CharField(max_length=100)
    cnpj = models.CharField(max_length=14)
    state_registration = models.CharField(max_length=14, null=True, blank=True)
    note = models.TextField(max_length=500, null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    city = models.ForeignKey('api.Cities', on_delete=models.PROTECT)
    supplier_category = models.ForeignKey('api.SuppliersCategories', on_delete=models.PROTECT)
    supplier_status  = models.ForeignKey('api.SuppliersStatus', on_delete=models.PROTECT, default=1)
    supplier_type = models.ForeignKey('api.SuppliersTypes', on_delete=models.PROTECT)

    def __str__(self):
        return self.business_name

    class Meta:
        db_table = 'suppliers'
