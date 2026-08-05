from django.apps import AppConfig


class AccountsConfig(AppConfig):
    name = 'accounts'


    def ready(self):
        from accounts.signals import create_profile, create_username_profile
