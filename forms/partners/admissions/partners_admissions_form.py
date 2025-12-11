# ---------------------
# Importações necessárias para formulários Django e os modelos relacionados.
from django import forms
from api.models.partners import (
    PartnersAdmissions,
    PartnersBanksAccounts  # <-- Necessário para filtrar
)
from django.utils import timezone
from datetime import timedelta, datetime
# ---------------------

#####################################################################################################################
# Formulário para informações de Admissão de Parceiros
class PartnersAdmissionsForm(forms.ModelForm):
    """
    Formulário para registrar e editar os detalhes da admissão de um parceiro.
    """
    def __init__(self, *args, **kwargs):
        # Recebe o parceiro enviado pela view
        partner = kwargs.pop('partner', None)

        super().__init__(*args, **kwargs)

        foreign_key_fields = [
            'partner', 'occupation', 'education_level', 'marital_status',
            'bank_account', 'admission_status'
        ]

        field_order_map = {
            'partner': 'id',
            'occupation': 'occupation',
            'education_level': 'education_level',
            'marital_status': 'status',
            'bank_account': 'bank_account',
            'admission_status': 'status',
        }

        # -----------------------
        # Valores padrão
        # -----------------------
        self.fields['has_disability'].initial = 'False'
        self.fields['has_children'].initial = 'False'
        self.fields['kinship'].initial = 'False'
        self.fields['first_job'].initial = 'False'

        # -----------------------
        # FILTRO DA CONTA BANCÁRIA
        # -----------------------
        if partner:
            self.fields['bank_account'].queryset = PartnersBanksAccounts.objects.filter(
                partner=partner,
                bank_account_status__account_status = 'Ativa',
                deleted_at__isnull=True
            )
        else:
            self.fields['bank_account'].queryset = PartnersBanksAccounts.objects.none()

        # -----------------------
        # Demais campos FK
        # -----------------------
        for field_name in foreign_key_fields:
            if field_name in self.fields:
                field = self.fields[field_name]

                if hasattr(field, 'queryset'):
                    field.empty_label = None

                    if field_name in field_order_map:
                        field.queryset = field.queryset.order_by(field_order_map[field_name])

                field.widget.attrs.update({
                    'class': 'form-select form-select-lg select-searchable'
                })

        # -----------------------
        # Valores iniciais JSON
        # -----------------------
        self.initial['dependents_data'] = self.instance.dependents_data
        self.initial['other_courses'] = self.instance.other_courses
        self.initial['kinsman_data'] = self.instance.kinsman_data
    

    class Meta:
        model = PartnersAdmissions
        fields = [
            'occupation', 'admission_date', 'registration', 'salary',
            'ctps_number', 'pis', 'education_level', 'marital_status',
            'bank_account', 'father_alive', 'mother_alive',
            'has_children', 'has_disability', 'disability_description', 'kinship',
            'kinsman_data', 'first_job', 'medical_exam', 'obs', 'reason',
            'dependents_data', 'other_courses'
        ]

        widgets = {
            'admission_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control form-control-lg'}, format='%Y-%m-%d'),
            'registration': forms.NumberInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nº da Matrícula'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'R$ 0,00'}),
            'ctps_number': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Número da CTPS'}),
            'pis': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Número do PIS'}),

            'father_alive': forms.Select(choices=[(True, 'Sim'), (False, 'Não')], attrs={'class': 'form-select form-control-lg'}),
            'mother_alive': forms.Select(choices=[(True, 'Sim'), (False, 'Não')], attrs={'class': 'form-select form-control-lg'}),
            'has_children': forms.Select(choices=[(True, 'Sim'), (False, 'Não')], attrs={'class': 'form-select form-control-lg'}),
            'has_disability': forms.Select(choices=[(True, 'Sim'), (False, 'Não')], attrs={'class': 'form-select form-control-lg'}),
            'kinship': forms.Select(choices=[(True, 'Sim'), (False, 'Não')], attrs={'class': 'form-select form-control-lg'}),
            'first_job': forms.Select(choices=[(True, 'Sim'), (False, 'Não')], attrs={'class': 'form-select form-control-lg'}),
            'medical_exam': forms.Select(choices=[(True, 'Sim'), (False, 'Não')], attrs={'class': 'form-select form-control-lg'}),

            'disability_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'obs': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),

            'kinsman_data': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'dependents_data': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'other_courses': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

        labels = {
            'occupation': 'Cargo/Ocupação',
            'admission_date': 'Data de admissão',
            'registration': 'Matrícula',
            'salary': 'Salário',
            'ctps_number': 'Nº da CTPS',
            'pis': 'Nº do PIS',
            'education_level': 'Nível de escolaridade',
            'marital_status': 'Estado civil',
            'bank_account': 'Conta bancária',
            'father_alive': 'Pai vivo?',
            'mother_alive': 'Mãe viva?',
            'has_children': 'Possui filhos?',
            'dependents_data': 'Dados dos dependentes',
            'other_courses': 'Outros cursos',
            'has_disability': 'Possui alguma deficiência?',
            'disability_description': 'Descrição da deficiência',
            'kinship': 'Possui parente na empresa?',
            'kinsman_data': 'Dados do parente',
            'first_job': 'Primeiro emprego?',
            'medical_exam': 'Exame médico realizado?',
            'obs': 'Observações',
            'reason': 'Motivo',
        }

    # -------------------------------------------------------------------------
    # CLEAN (mantido exatamente como no original, sem mudanças)
    # -------------------------------------------------------------------------
    def clean(self):
        cleaned_data = super().clean()

    # -------------------------------------------------------------------------
    # Deficiência
    # -------------------------------------------------------------------------
       
        has_disability = cleaned_data.get('has_disability')
        disability_description = cleaned_data.get('disability_description')

        if has_disability:
            if disability_description:
                cleaned_data['disability_description'] = disability_description
            else:
                self.add_error(None, 'Informe a descrição da deficiência!')

    # -------------------------------------------------------------------------
    # Dependentes
    # -------------------------------------------------------------------------

        has_children = cleaned_data.get('has_children')
        kinship = cleaned_data.get('kinship')

        dependents_data = None
        if has_children:
            for key in self.data.keys():
                if key.startswith("dependent_name_") and self.data[key]:
                    index = key.split('_')[-1]
                    cpf_field = f'dependent_cpf_{index}'
                    cpf_value = self.data.get(cpf_field, "").strip()
                    name_value = self.data[key].strip()
                    if name_value and cpf_value:
                        dependents_data = []
                        dependents_data.append({"dependent_name": name_value, "dependent_cpf": cpf_value})
                    else:
                        self.add_error(None, "Preencha nome e CPF do dependente!")
                else:
                    continue

        cleaned_data['dependents_data'] = dependents_data

    # -------------------------------------------------------------------------
    # Cursos
    # -------------------------------------------------------------------------
        other_courses = None
        for key in self.data.keys():
            if key.startswith("other_courses_") and self.data[key]:
                index = key.split('_')[-1]
                workload_field = f'workload_{index}'
                workload_value = self.data.get(workload_field, "").strip()
                course_value = self.data[key].strip()

                if course_value and workload_value:
                    other_courses = []
                    other_courses.append({"course": course_value, "workload": workload_value})
                else:
                    self.add_error(None, "Preencha o curso e sua carga horária.")

        cleaned_data['other_courses'] = other_courses

    # -------------------------------------------------------------------------
    # Parentesco
    # -------------------------------------------------------------------------
        kinsman_data = None
        if kinship:
            kinship_type = self.data.get("kinship_type", "").strip()
            kinsman_name = self.data.get("kinsman_name", "").strip()
            kinsman_cpf = self.data.get("kinsman_cpf", "").strip()

            if kinship_type and kinsman_name and kinsman_cpf:
                kinsman_data = {
                    "kinship_type": kinship_type,
                    "kinsman_name": kinsman_name,
                    "kinsman_cpf": kinsman_cpf,
                }
            else:
                self.add_error(None, "Informe grau de parentesco, nome e CPF do parente.")

        cleaned_data['kinsman_data'] = kinsman_data

    # -------------------------------------------------------------------------
    # Matrícula
    # -------------------------------------------------------------------------

        registration = self.cleaned_data.get('registration')

        if registration:
            valid_registration = PartnersAdmissions.objects.filter(
                registration=registration,
                deleted_at__isnull=True
            ).exclude(
                admission_status__status='Cancelada'
            )


            if self.instance.pk:
                valid_registration = valid_registration.exclude(pk=self.instance.pk)

            if valid_registration.exists():
                self.add_error(None, "Esta matrícula já está em uso!")


    # -------------------------------------------------------------------------
    # Data de admissão
    # -------------------------------------------------------------------------
        admission_date = self.cleaned_data.get('admission_date')
        today = timezone.localdate()

        if admission_date:
            min_date = today - timedelta(days=15)
            max_date = today + timedelta(days=15)

            if not (min_date <= admission_date <= max_date):
                raise forms.ValidationError(
                    f"A data de admissão deve estar entre {datetime.strftime(min_date,'%d/%m/%Y')} e {datetime.strftime(max_date,'%d/%m/%Y')}!"
                )

        return cleaned_data
