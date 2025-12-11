# ---------------------
# Configuração da aplicação 'api' no Django.
# Esta classe define a configuração padrão da aplicação,
# incluindo o nome do app e o tipo de campo auto-incremental padrão para os modelos.
# ---------------------
from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'  # Define o tipo de campo padrão para chaves primárias como BigAutoField
    name = 'api'  # Nome da aplicação registrado no Django

    def ready(self):
        import api.signals.audits