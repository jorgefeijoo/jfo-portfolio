from django.apps import AppConfig


class WebConfig(AppConfig):
    name = 'web'
    default_auto_field = 'django.db.models.BigAutoField'

    def ready(self):
        from . import comprobaciones  # noqa: F401  (registra las comprobaciones del contenido)
