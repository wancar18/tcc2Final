from django import forms
from django.utils.translation import gettext_lazy as _
from api.models.partners import PartnersBanksAccounts

class PartnersBanksAccountsForm(forms.ModelForm):
    class Meta:
        model = PartnersBanksAccounts
        fields = [
            'bank_account',
            'bank_agency',
            'pix',
            'bank_account_type',
            'bank',
        ]
        
        labels = {
            'bank_account': _('Conta Bancária'),
            'bank_agency': _('Agência'),
            'pix': _('Chave PIX'),
            'bank_account_type': _('Tipo de Conta'),
            'bank': _('Banco'),
        }

        widgets = {
            'bank_account': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Número da conta'),
            }),
            'bank_agency': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Número da agência'),
            }),
            'pix': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Informe a chave PIX'),
            }),
            'bank_account_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'bank': forms.Select(attrs={
                'class': 'form-select',
            }),
        }

    # =========================================================
    # UPDATE: apenas pix e bank_account_type podem ser alterados
    # =========================================================
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Se estiver editando
        if self.instance and self.instance.pk:

            # Campos que devem permanecer fixos no update
            fixed_fields = ["bank_account", "bank_agency", "bank"]

            for field in fixed_fields:
                self.fields[field].required = False
                self.fields[field].widget.attrs['readonly'] = True
                self.fields[field].widget.attrs['disabled'] = True

            # Campos editáveis no update
            editable_fields = ["pix", "bank_account_type"]
            for field in editable_fields:
                self.fields[field].required = False

    # Evita que campos desabilitados sejam sobrescritos com None
    def clean(self):
        cleaned_data = super().clean()

        # Se estiver editando, preserva os campos não editáveis
        if self.instance and self.instance.pk:
            cleaned_data["bank_account"] = self.instance.bank_account
            cleaned_data["bank_agency"] = self.instance.bank_agency
            cleaned_data["bank"] = self.instance.bank

        return cleaned_data
