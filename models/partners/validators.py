from django.core.exceptions import ValidationError
import re

# ---------------------
# Função para validar CPF.
# Remove caracteres não numéricos, verifica comprimento, verifica se todos os dígitos são iguais
# e realiza cálculo dos dígitos verificadores para validar o CPF.
# Levanta ValidationError se inválido.
# ---------------------
def validator_cpf(cpf):
    cpf = re.sub(r'[^0-9]', '', cpf)
    if len(cpf) != 11:
        raise ValidationError("O CPF deve ter 11 dígitos.")
    if cpf == cpf[0] * 11:
        raise ValidationError("CPF inválido.")
    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    primeiro_digito = (soma * 10 % 11) % 10
    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
    segundo_digito = (soma * 10 % 11) % 10
    if int(cpf[9]) != primeiro_digito or int(cpf[10]) != segundo_digito:
        raise ValidationError("CPF inválido.")
    
# ---------------------
# Função para validar CNPJ.
# Remove caracteres não numéricos, verifica comprimento, verifica se todos os dígitos são iguais
# e realiza cálculo dos dígitos verificadores para validar o CNPJ.
# Levanta ValidationError se inválido.
# ---------------------
def validator_cnpj(cnpj):
    cnpj = re.sub(r'[^0-9]', '', cnpj)
    if len(cnpj) != 14:
        raise ValidationError("O CNPJ deve ter 14 dígitos.")
    if cnpj == cnpj[0] * 14:
        raise ValidationError("CNPJ inválido.")
    pesos = [6, 7, 8, 9, 2, 3, 4, 5]
    soma1 = sum(int(cnpj[i]) * pesos[i % 8] for i in range(12))
    primeiro_digito = (soma1 % 11) % 10
    soma2 = sum(int(cnpj[i]) * pesos[(i + 1) % 8] for i in range(13))
    segundo_digito = (soma2 % 11) % 10
    if int(cnpj[12]) != primeiro_digito or int(cnpj[13]) != segundo_digito:
        raise ValidationError("CNPJ inválido.")