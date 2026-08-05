from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from accounts.models import CustomUser, Profile

@receiver(post_save, sender=CustomUser)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(pre_save, sender=CustomUser)
def create_username_profile(sender, instance, **kwargs):
    if instance:
        if instance.username.lower() == "sali":
            instance.username += "NOT"
            instance.save()