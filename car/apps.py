from django.apps import AppConfig


class CarConfig(AppConfig):
    name = 'car'


    def ready(self):
        from car.signals import create_cars_with_slug