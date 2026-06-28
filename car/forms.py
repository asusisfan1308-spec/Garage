from django import forms
from .models import Car


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        # Добавили 'image' в список полей
        fields = ['brand', 'model', 'year', 'color', 'price', 'mileage', 'image']

        widgets = {
            'brand': forms.TextInput(attrs={'class': 'form-control'}),
            'model': forms.TextInput(attrs={'class': 'form-control'}),
            'year': forms.TextInput(attrs={'class': 'form-control'}),
            'color': forms.TextInput(attrs={'class': 'form-control'}),
            'price': forms.TextInput(attrs={'class': 'form-control'}),
            'mileage': forms.TextInput(attrs={'class': 'form-control'}),
            # Виджет для красивого отображения поля выбора файла
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }