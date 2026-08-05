from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.utils.text import slugify

from car.models import Car
@receiver(pre_save, sender=Car)
def create_cars_with_slug(sender, instance,  **kwargs):
    if instance:
        instance.slug = slugify(instance.model)
        #instance.save()
