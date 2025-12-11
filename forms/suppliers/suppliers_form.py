from django import forms
from api.models.suppliers import SuppliersTypes, SuppliersStatus, Suppliers, SuppliersCategories
from api.models.geolocation import Cities

#####################################################################################################################
# CREATE FORM
class SuppliersForm(forms.ModelForm):
    cnpj = forms.CharField(
        max_length=18,
        required=False,
        widget=forms.TextInput(
            attrs={'class': 'form-control form-control-lg', 'placeholder': 'CNPJ'}
        )
    )

    contact_phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(
            attrs={'class': 'form-control form-control-lg', 'placeholder': 'Telefone celular'}
        )
    )

    supplier_phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(
            attrs={'class': 'form-control form-control-lg', 'placeholder': 'Telefone fixo'}
        )
    )

    cep = forms.CharField(
        max_length=9,
        widget=forms.TextInput(
            attrs={'class': 'form-control form-control-lg', 'placeholder': 'CEP'}
        )
    )

    class Meta:
        model = Suppliers
        fields = [
            'business_name', 'contact_name', 'contact_email', 'contact_phone',
            'supplier_phone', 'supplier_email', 'street', 'complement', 'number',
            'neighborhood', 'city', 'cep', 'supplier_site', 'supplier_type',
            'supplier_category', 'cnpj', 'state_registration', 'note'
        ]

        widgets = {
            'business_name': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Razão social'}),
            'contact_name': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nome do representante'}),
            'contact_email': forms.EmailInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'E-mail do representante'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Telefone do representante'}),
            'supplier_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Telefone do fornecedor'}),
            'supplier_email': forms.EmailInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'E-mail do fornecedor'}),
            'street': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Logradouro'}),
            'complement': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Complemento'}),
            'number': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Número'}),
            'neighborhood': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Bairro'}),
            'city': forms.Select(attrs={'class': 'form-control form-control-lg'}),
            'cep': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CEP'}),
            'supplier_site': forms.URLInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Site do fornecedor'}),
            'supplier_type': forms.Select(attrs={'class': 'form-control form-control-lg'}),
            'supplier_category': forms.Select(attrs={'class': 'form-control form-control-lg'}),
            'cnpj': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CNPJ'}),
            'state_registration': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Inscrição estadual'}),
            'note': forms.Textarea(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Observação', 'style': 'height:12.5vh;'}),
        }

        labels = {
            'business_name': 'Razão social',
            'contact_name': 'Nome do representante',
            'contact_email': 'E-mail do representante',
            'contact_phone': 'Telefone do representante',
            'supplier_phone': 'Telefone do fornecedor',
            'supplier_email': 'E-mail do fornecedor',
            'street': 'Logradouro',
            'complement': 'Complemento',
            'number': 'Número',
            'neighborhood': 'Bairro',
            'city': 'Cidade',
            'cep': 'CEP',
            'supplier_site': 'Site do fornecedor',
            'supplier_type': 'Tipo de fornecedor',
            'supplier_category': 'Categoria',
            'cnpj': 'CNPJ',
            'state_registration': 'Inscrição estadual',
            'note': 'Observação'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['city'].queryset = Cities.objects.all().order_by('city')
        self.fields['supplier_type'].queryset = SuppliersTypes.objects.filter(deleted_at__isnull=True)
        self.fields['supplier_category'].queryset = SuppliersCategories.objects.filter(deleted_at__isnull=True)

        for field in ['supplier_type', 'supplier_category', 'city']:
            self.fields[field].empty_label = None

    def clean(self):
        cleaned_data = super().clean()
        clean_fields = ['cnpj', 'supplier_phone', 'contact_phone', 'cep']

        for field in clean_fields:
            value = cleaned_data.get(field)
            if value:
                cleaned_data[field] = value.replace('.', '').replace('-', '').replace('(', '')\
                                           .replace(')', '').replace('/', '').replace(' ', '').strip()
        return cleaned_data

#####################################################################################################################
# CHANGE FORM
class SuppliersChangeForm(forms.ModelForm):

    class Meta:
        model = Suppliers
        fields = [
            'business_name', 'contact_name', 'contact_email', 'contact_phone',
            'supplier_phone', 'supplier_email', 'street', 'complement', 'number',
            'neighborhood', 'city', 'cep', 'supplier_site', 'supplier_type',
            'supplier_category', 'cnpj', 'state_registration', 'note'
        ]

        widgets = {
            'business_name': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'contact_name': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'contact_email': forms.EmailInput(attrs={'class': 'form-control form-control-lg'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'supplier_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'supplier_email': forms.EmailInput(attrs={'class': 'form-control form-control-lg'}),
            'street': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'complement': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'number': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'neighborhood': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'city': forms.Select(attrs={'class': 'form-control form-control-lg'}),
            'cep': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'supplier_site': forms.URLInput(attrs={'class': 'form-control form-control-lg'}),
            'supplier_type': forms.Select(attrs={'class': 'form-control form-control-lg'}),
            'supplier_category': forms.Select(attrs={'class': 'form-control form-control-lg'}),
            'cnpj': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'state_registration': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'note': forms.Textarea(attrs={'class': 'form-control form-control-lg', 'style': 'height:12.5vh;'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['city'].queryset = Cities.objects.all().order_by('city')
        self.fields['supplier_type'].queryset = SuppliersTypes.objects.filter(deleted_at__isnull=True)
        self.fields['supplier_category'].queryset = SuppliersCategories.objects.filter(deleted_at__isnull=True)

        for field in ['supplier_type', 'supplier_category', 'city']:
            self.fields[field].empty_label = None

    def clean(self):
        cleaned_data = super().clean()
        clean_fields = ['cnpj', 'supplier_phone', 'contact_phone', 'cep']

        for field in clean_fields:
            value = cleaned_data.get(field)
            if value:
                cleaned_data[field] = value.replace('.', '').replace('-', '').replace('(', '')\
                                           .replace(')', '').replace('/', '').replace(' ', '').strip()
        return cleaned_data
