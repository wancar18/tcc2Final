# ---------------------
# Importações necessárias
from django import forms
from api.models.partners import (
    PartnersDemissions,
    PartnersAdmissions,
    DemissionsStatus,
    DemissionsTypes
)
# ---------------------

class PartnersDemissionsForm(forms.ModelForm):

    class Meta:
        model = PartnersDemissions
        fields = [
            'notice_date',
            'demission_date',
            'demission_reason',
            'note',
            'exit_medical_exam',
            'demission_type'
        ]

        widgets = {
            'notice_date': forms.DateInput(
                attrs={'class': 'form-control form-control-lg', 'type': 'date'},
                format='%Y-%m-%d'
            ),
            'demission_date': forms.DateInput(
                attrs={'class': 'form-control form-control-lg', 'type': 'date'},
                format='%Y-%m-%d'
            ),
            'demission_reason': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Motivo da demissão'}
            ),
            'note': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observações adicionais'}
            ),
            'exit_medical_exam': forms.Select(
                choices=[(True, 'Sim'), (False, 'Não')],
                attrs={'class': 'form-select form-control-lg'}
            ),
        }

        labels = {
            'notice_date': 'Data do Aviso Prévio',
            'demission_date': 'Data da Demissão',
            'demission_reason': 'Motivo da Demissão',
            'note': 'Observações',
            'exit_medical_exam': 'Exame médico demissional realizado?',
            'demission_type': 'Tipo de Demissão',
        }

    def __init__(self, *args, **kwargs):
        """
        Funciona tanto para Create quanto para Update:
        - Se admission for passado pela View, usa ele.
        - Se NÃO for passado (Update), pega a admission do instance.
        """
        self.admission = kwargs.pop('admission', None)

        super().__init__(*args, **kwargs)

        # Se for UPDATE e admission não veio via kwargs, pega pelo instance
        if not self.admission and self.instance and self.instance.pk:
            self.admission = self.instance.admission

        # Apenas campos que realmente existem no form
        foreign_key_fields = ['demission_type']

        for field_name in foreign_key_fields:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({
                    'class': 'form-select form-control-lg'
                })

    def clean(self):
        cleaned_data = super().clean()

        notice_date = cleaned_data.get('notice_date')
        demission_date = cleaned_data.get('demission_date')

        if self.admission:

            admission_date = self.admission.admission_date

            if notice_date and notice_date < admission_date:
                self.add_error(
                    'notice_date',
                    "A data de aviso prévio não pode ser anterior à data de admissão."
                )

            if demission_date and demission_date < admission_date:
                self.add_error(
                    'demission_date',
                    "A data de demissão não pode ser anterior à data de admissão."
                )

        return cleaned_data
