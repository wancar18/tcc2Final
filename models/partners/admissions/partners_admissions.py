# ---------------------
# Importações necessárias para modelos Django, expressões regulares para validação,
# exceções de validação e tradução de mensagens.
from django.db import models
from django.utils.translation import gettext_lazy as _
from api.models.occupations import Occupations
# ---------------------

#####################################################################################################################

# ---------------------
# Modelo PartnersAdmissions: informações de admissão de parceiros.
# ---------------------
class PartnersAdmissions(models.Model):
    admission_date = models.DateField()
    demission_date = models.DateField(blank=True, null=True, default=None)
    registration = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    ctps_number = models.TextField(max_length=11)
    pis = models.TextField(max_length=11)
    father_alive = models.BooleanField()
    mother_alive = models.BooleanField()
    has_children = models.BooleanField()
    dependents_data = models.JSONField(blank=True, null=True)
    other_courses = models.JSONField(blank=True, null=True)
    has_disability = models.BooleanField()
    disability_description = models.TextField(max_length=255, blank=True, null=True)
    kinship = models.BooleanField()
    kinsman_data = models.JSONField(blank=True, null=True)
    first_job = models.BooleanField()
    medical_exam = models.BooleanField()
    obs = models.TextField(max_length=255, blank=True, null=True)
    reason = models.TextField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    admission_status  = models.ForeignKey('api.AdmissionsStatus', on_delete=models.PROTECT, default=1)
    bank_account = models.ForeignKey('api.PartnersBanksAccounts', on_delete=models.PROTECT)
    education_level = models.ForeignKey('api.EducationLevels', on_delete=models.PROTECT)
    occupation = models.ForeignKey('api.Occupations', on_delete=models.PROTECT)
    marital_status = models.ForeignKey('api.MaritalStatus', on_delete=models.PROTECT)
    partner = models.ForeignKey('api.Partners', on_delete=models.PROTECT)

    class Meta:
        db_table = 'partners_admissions'

#####################################################################################################################
