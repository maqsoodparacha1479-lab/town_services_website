from django.apps import AppConfig
def ready(self):
        import basic_app.signals


class BasicAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'basic_app'
