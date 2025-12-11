# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.partners import PartnersServiceContracts, PartnersBanksAccounts
# ---------------------

#####################################################################################################################
# Formulário para Contratos de Serviço de Parceiros
class PartnersServiceContractsForm(forms.ModelForm):
    """
    Formulário para registrar e editar os contratos de serviço de um parceiro.
    """

    def __init__(self, *args, **kwargs):
        """
        Ajusta dinamicamente os campos FK e limita as contas bancárias ao parceiro.
        Funciona tanto no CREATE quanto no UPDATE.
        """
        partner = kwargs.pop('partner', None)  # partner vindo da view
        super().__init__(*args, **kwargs)

        # ===============================
        # DEFINIR PARTNER NO UPDATE
        # ===============================
        if not partner and self.instance.pk:
            partner = self.instance.partner

        # ===============================
        # FILTRA AS CONTAS BANCÁRIAS
        # ===============================
        if partner and 'bank_account' in self.fields:
            self.fields['bank_account'].queryset = PartnersBanksAccounts.objects.filter(
                partner=partner,
                bank_account_status__account_status = 'Ativa',
                deleted_at__isnull=True
            )
        else:
            self.fields['bank_account'].queryset = PartnersBanksAccounts.objects.none()

        # ===============================
        # CSS para campos FK
        # ===============================
        foreign_key_fields = ['partner', 'service_contract_status', 'bank_account']
        for field_name in foreign_key_fields:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({'class': 'form-select form-control-lg'})

    class Meta:
        model = PartnersServiceContracts
        fields = [
            # Detalhes Principais
            'contract_scope', 'value',
            # Datas
            'start_date', 'estimated_end_date', 'end_date',
            # Informações Financeiras
            'bank_account',
            # Observações e Justificativas
            'obs', 'reason',
        ]

        widgets = {
            'contract_scope': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descreva o escopo do serviço contratado'}),
            'value': forms.NumberInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'R$ 0,00'}),

            'start_date': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'}, format='%Y-%m-%d'),
            'estimated_end_date': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'}, format='%Y-%m-%d'),
            'end_date': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'}, format='%Y-%m-%d'),

            'obs': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observações gerais sobre o contrato'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Motivo ou justificativa para o contrato'}),
        }

        labels = {
            'contract_scope': 'Escopo do Contrato',
            'value': 'Valor do Contrato',

            'start_date': 'Data de Início',
            'estimated_end_date': 'Data Estimada de Término',
            'end_date': 'Data de Término Efetivo',

            'bank_account': 'Conta Bancária para Pagamento',

            'obs': 'Observações',
            'reason': 'Motivo/Justificativa',
        }

    # ===============================
    # VALIDAÇÃO
    # ===============================
    def clean(self):
        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        estimated_end_date = cleaned_data.get('estimated_end_date')
        end_date = cleaned_data.get('end_date')

        # Só valida se ambos estiverem preenchidos
        if start_date and estimated_end_date and start_date > estimated_end_date:
            self.add_error(
                'estimated_end_date',
                'A data prevista de término não pode ser anterior à data de início do contrato!'
            )
        
        return cleaned_data

#####################################################################################################################
