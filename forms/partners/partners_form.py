# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.partners import Partners, PartnersTypes, PartnersStatus
from api.models.geolocation import Cities, Nationalities
from api.models.social_factors import Races, Genders
# ---------------------

#####################################################################################################################
# Formulário para a CRIAÇÃO de Parceiros
class PartnersForm(forms.ModelForm):
    """
    Formulário para a criação de novos parceiros.
    Ele lida com a renderização dos campos e a validação customizada para um novo registro.
    """
    cpf = forms.CharField(
        max_length=14,
        required=False,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'CPF'
            }
        )
    )

    cnpj = forms.CharField(
        max_length=18,
        required=False,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'CNPJ',
            }
        )
    )

    mobile_phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Telefone celular',
            }
        )
    )

    landline_phone = forms.CharField(
        max_length=14,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Telefone fixo',
            }
        )
    )

    cep = forms.CharField(
        max_length=9,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Telefone fixo',
            }
        )
    )
    class Meta:
        model = Partners
        fields = [
            # Identificação Pessoal
            'name', 'date_of_birth', 'gender', 'race', 'nationality',
            # Documentos
            'partner_type', 'cpf', 'cnpj', 'rg',
            # Contato
            'email', 'landline_phone', 'mobile_phone',
            # Endereço
            'cep', 'street', 'number', 'complement', 'neighborhood', 'city',
            # Status do Parceiro
            # 'partner_status'
        ]

        widgets = {
            # Identificação Pessoal
            'name': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nome completo'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'}, format='%Y-%m-%d'),

            # Documentos
            # 'cpf': forms.TextInput(max_length=1,attrs={'class': 'form-control form-control-lg', 'placeholder': 'CPF'}),
            # 'cnpj': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CNPJ'}),
            'rg': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'RG'}),

            # Contato
            'email': forms.EmailInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'E-mail'}),
            # 'landline_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Telefone fixo'}),
            # 'mobile_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Celular'}),

            # Endereço
            'cep': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CEP'}),
            'street': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Logradouro'}),
            'number': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Número'}),
            'complement': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Complemento'}),
            'neighborhood': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Bairro'}),
        }

        labels = {
            # Identificação Pessoal
            'name': 'Nome',
            'date_of_birth': 'Data de nascimento',
            'gender': 'Gênero',
            'race': 'Raça/Cor',
            'nationality': 'Nacionalidade',

            # Documentos
            'partner_type': 'Tipo de Parceiro',
            'cpf': 'CPF',
            'cnpj': 'CNPJ',
            'rg': 'RG',

            # Contato
            'email': 'E-mail',
            'landline_phone': 'Telefone fixo',
            'mobile_phone': 'Celular',

            # Endereço
            'cep': 'CEP',
            'street': 'Logradouro',
            'number': 'Número',
            'complement': 'Complemento',
            'neighborhood': 'Bairro',
            'city': 'Cidade',
            
            # Status do Parceiro
            # 'partner_status': 'Status',
        }

    def __init__(self, *args, **kwargs):
        """
        Sobrescreve o inicializador para configurar dinamicamente os campos
        de chave estrangeira (ForeignKey), aplicando classes CSS.
        """
        super().__init__(*args, **kwargs)
        
        foreign_key_fields = ['partner_type', 'gender', 'race', 'nationality', 'city', 'partner_status']
        for field_name in foreign_key_fields:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({'class': 'form-control form-control-lg'})

    def clean(self):

        """
        Validação customizada para garantir que CPF e CNPJ sejam preenchidos
        corretamente com base no 'partner_type' selecionado.
        """
        cleaned_data = super().clean()

        
        partner_type = cleaned_data.get("partner_type")
        cpf = cleaned_data.get("cpf")
        cnpj = cleaned_data.get("cnpj")

        if not partner_type:
            self.add_error('partner_type', "Tipo de parceiro é obrigatório.")
            return cleaned_data

        if partner_type.id == 1: # Pessoa Física
            if not cpf:
                self.add_error('cpf', "Para pessoa física, o CPF é obrigatório.")
            if cnpj:
                cleaned_data['cnpj'] = ''

        elif partner_type.id == 2: # Pessoa Jurídica
            if not cnpj:
                self.add_error('cnpj', "Para pessoa jurídica, o CNPJ é obrigatório.")
            if cpf:
                cleaned_data['cpf'] = ''

        elif partner_type.id == 3: # MEI (Física e Jurídica)
            if not cpf:
                self.add_error('cpf', "Para MEI, o CPF é obrigatório.")
            if not cnpj:
                self.add_error('cnpj', "Para MEI, o CNPJ é obrigatório.")

        
        clean_fields = ['cpf', 'cnpj', 'mobile_phone', 'landline_phone', 'cep']

        for field in clean_fields:
            value = cleaned_data.get(field)
            if value:
                # Remove -, ., (), / e espaços
                cleaned = (
                    value.replace('.', '')
                         .replace('-', '')
                         .replace('(', '')
                         .replace(')', '')
                         .replace('/', '')
                         .replace(' ', '').strip()
                )
                cleaned_data[field] = cleaned


        return cleaned_data

#####################################################################################################################
# Formulário para a ALTERAÇÃO de Parceiros
class PartnersChangeForm(forms.ModelForm):
    """
    Formulário para a edição de um parceiro existente.
    Possui a mesma estrutura do formulário de criação, mas é uma classe separada.
    """
    class Meta:
        model = Partners
        fields = [
            # Identificação Pessoal
            'name', 'date_of_birth', 'gender', 'race', 'nationality',
            # Documentos
            'partner_type', 'cpf', 'cnpj', 'rg',
            # Contato
            'email', 'landline_phone', 'mobile_phone',
            # Endereço
            'cep', 'street', 'number', 'complement', 'neighborhood', 'city',
            # Status do Parceiro
            # 'partner_status'
        ]

        widgets = {
            # Identificação Pessoal
            'name': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nome completo'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control form-control-lg', 'type': 'date'}, format='%Y-%m-%d'),

            # Documentos
            'cpf': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CPF'}),
            'cnpj': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CNPJ'}),
            'rg': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'RG'}),

            # Contato
            'email': forms.EmailInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'E-mail'}),
            'landline_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Telefone fixo'}),
            'mobile_phone': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Celular'}),

            # Endereço
            'cep': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'CEP'}),
            'street': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Logradouro'}),
            'number': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Número'}),
            'complement': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Complemento'}),
            'neighborhood': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Bairro'}),
        }

        labels = {
            # Identificação Pessoal
            'name': 'Nome',
            'date_of_birth': 'Data de nascimento',
            'gender': 'Gênero',
            'race': 'Raça/Cor',
            'nationality': 'Nacionalidade',

            # Documentos
            'partner_type': 'Tipo de Parceiro',
            'cpf': 'CPF',
            'cnpj': 'CNPJ',
            'rg': 'RG',

            # Contato
            'email': 'E-mail',
            'landline_phone': 'Telefone fixo',
            'mobile_phone': 'Celular',

            # Endereço
            'cep': 'CEP',
            'street': 'Logradouro',
            'number': 'Número',
            'complement': 'Complemento',
            'neighborhood': 'Bairro',
            'city': 'Cidade',
            
            # Status do Parceiro
            # 'partner_status': 'Status',
        }

    def __init__(self, *args, **kwargs):
        """
        Sobrescreve o inicializador para configurar dinamicamente os campos
        de chave estrangeira (ForeignKey), aplicando classes CSS.
        """
        super().__init__(*args, **kwargs)
        
        foreign_key_fields = ['partner_type', 'gender', 'race', 'nationality', 'city']
        for field_name in foreign_key_fields:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({'class': 'form-control form-control-lg'})

    def clean(self):

        """
        Validação customizada para garantir que CPF e CNPJ sejam preenchidos
        corretamente com base no 'partner_type' selecionado.
        """
        cleaned_data = super().clean()
        partner_type = cleaned_data.get("partner_type")
        cpf = cleaned_data.get("cpf")
        cnpj = cleaned_data.get("cnpj")

        if not partner_type:
            self.add_error('partner_type', "Tipo de parceiro é obrigatório.")
            return cleaned_data

        if partner_type.id == 1: # Pessoa Física
            if not cpf:
                self.add_error('cpf', "Para pessoa física, o CPF é obrigatório.")
            if cnpj:
                cleaned_data['cnpj'] = ''

        elif partner_type.id == 2: # Pessoa Jurídica
            if not cnpj:
                self.add_error('cnpj', "Para pessoa jurídica, o CNPJ é obrigatório.")
            if cpf:
                cleaned_data['cpf'] = ''

        elif partner_type.id == 3: # MEI (Física e Jurídica)
            if not cpf:
                self.add_error('cpf', "Para MEI, o CPF é obrigatório.")
            if not cnpj:
                self.add_error('cnpj', "Para MEI, o CNPJ é obrigatório.")

        clean_fields = ['cpf', 'cnpj', 'mobile_phone', 'landline_phone', 'cep']
        for field in clean_fields:
            value = cleaned_data.get(field)
            if value:
                # Remove -, ., (), / e espaços
                cleaned = (
                    value.replace('.', '')
                         .replace('-', '')
                         .replace('(', '')
                         .replace(')', '')
                         .replace('/', '')
                         .replace(' ', '')
                )
                cleaned_data[field] = cleaned

        return cleaned_data
#####################################################################################################################