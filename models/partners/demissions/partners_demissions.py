# ---------------------
# Importações necessárias para modelos Django, expressões regulares para validação,
# exceções de validação e tradução de mensagens.
from django.db import models
from django.utils.translation import gettext_lazy as _

# ---------------------

#####################################################################################################################

# ---------------------
# Modelo PartnersDemissions: informações de demissão de parceiros.
# ---------------------
class PartnersDemissions(models.Model):
    notice_date = models.DateField()
    demission_date = models.DateField()
    demission_reason = models.TextField(max_length=255)
    note = models.TextField(max_length=255)
    exit_medical_exam = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    admission = models.ForeignKey('api.PartnersAdmissions', on_delete=models.PROTECT)
    demission_status =  models.ForeignKey('api.DemissionsStatus', on_delete=models.PROTECT, default= 1)
    demission_type = models.ForeignKey('api.DemissionsTypes', on_delete=models.PROTECT)


    class Meta:
        db_table = 'partners_demissions'

#####################################################################################################################
