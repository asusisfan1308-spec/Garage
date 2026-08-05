from django.contrib.auth.models import User
from django.db import models

from accounts.models import CustomUser


class Car(models.Model):
    brand = models.CharField(max_length=100)  # Chevrolet, BMW
    slug = models.SlugField(unique=True)
    model = models.CharField(max_length=100)  # Malibu, X5
    year = models.PositiveIntegerField()  # 2024
    color = models.CharField(max_length=50)  # Black, White
    price = models.DecimalField(max_digits=12, decimal_places=2)
    mileage = models.PositiveIntegerField()
    image = models.ImageField(upload_to='cars/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    likes=models.ManyToManyField(CustomUser, related_name='liked_cars', blank=True)

    def __str__(self):
        return f"{self.brand} {self.model}"

