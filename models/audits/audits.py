# api/models/audit.py
from django.db import models
from django.conf import settings
from django.core.serializers.json import DjangoJSONEncoder


class AuditsLogs(models.Model):
    ACTIONS = (
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    action = models.CharField(max_length=10, choices=ACTIONS)
    model = models.CharField(max_length=100)            # Nome do model auditado
    object_id = models.CharField(max_length=50)         # ID do registro afetado
    changes = models.JSONField(null=True, blank=True, encoder=DjangoJSONEncoder)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.created_at} - {self.user} - {self.action} - {self.model}"

    class Meta:
        db_table = "audits"   # ← Nome da tabela no PostgreSQL
        verbose_name = "Audit Log"
        verbose_name_plural = "Audit Logs"
