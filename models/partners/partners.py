# ---------------------
# Importações necessárias:
# - models: para criar os modelos do Django.
# - gettext_lazy: para tradução de mensagens de forma preguiçosa (útil em campos de exibição).
# - validator_cnpj e validator_cpf: funções personalizadas para validar CNPJ e CPF.
# ---------------------
from django.db import models
from django.utils.translation import gettext_lazy as _
from .validators import validator_cnpj, validator_cpf
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo Partners: representa parceiros (pessoas físicas ou jurídicas) no sistema.
# ---------------------
class Partners(models.Model):

    # ---------------------
    # Campos básicos de identificação
    # ---------------------
    name = models.CharField(max_length=100)  # Nome completo do parceiro
    date_of_birth = models.DateTimeField()  # Data de nascimento (ou fundação, se CNPJ)
    cpf = models.CharField(
        max_length=11, 
        blank=True, 
        null=True, 
        validators=[validator_cpf]  # Validação personalizada de CPF
    )
    cnpj = models.CharField(
        max_length=14, 
        blank=True, 
        null=True, 
        validators=[validator_cnpj]  # Validação personalizada de CNPJ
    )
    rg = models.CharField(max_length=20, blank=True, null=True)  # Documento de identidade
    email = models.EmailField()  # Email de contato

    # ---------------------
    # Contatos telefônicos
    # ---------------------
    landline_phone = models.CharField(max_length=10)  # Telefone fixo
    mobile_phone = models.CharField(max_length=11)    # Telefone móvel

    # ---------------------
    # Endereço
    # ---------------------
    cep = models.CharField(max_length=8)            # Código postal
    street = models.CharField(max_length=100)       # Logradouro
    number = models.CharField(max_length=5)         # Número do endereço
    complement = models.CharField(max_length=100)   # Complemento do endereço
    neighborhood  = models.CharField(max_length=100)  # Bairro

    # ---------------------
    # Controle de criação e atualização
    # ---------------------
    created_at = models.DateTimeField(auto_now_add=True)  # Data de criação do registro
    updated_at = models.DateTimeField(auto_now=True)      # Data da última atualização
    deleted_at = models.DateTimeField(null=True, blank=True)  # Data de exclusão lógica (soft delete)

    # ---------------------
    # Relacionamentos com outras tabelas (chaves estrangeiras)
    # ---------------------
    city = models.ForeignKey('api.Cities', on_delete=models.PROTECT)  # Cidade do parceiro
    gender = models.ForeignKey('api.Genders', on_delete=models.PROTECT)  # Gênero
    nationality = models.ForeignKey('api.Nationalities', on_delete=models.PROTECT)  # Nacionalidade
    partner_status = models.ForeignKey(
        'api.PartnersStatus', 
        on_delete=models.PROTECT, 
        default=1  # Status padrão (ex: inativo)
    )
    partner_type = models.ForeignKey('api.PartnersTypes', on_delete=models.PROTECT)  # Tipo de parceiro
    race = models.ForeignKey('api.Races', on_delete=models.PROTECT)  # Raça ou etnia

    # ---------------------
    # Representação em string do objeto
    # ---------------------
    def __str__(self):
        return self.name

    # ---------------------
    # Configurações adicionais do modelo
    # ---------------------
    class Meta:
        db_table = 'partners'  # Define o nome da tabela no banco de dados
