from gc import get_objects

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from accounts.views import login_view
from car.forms import CarForm
from .models import Car
from django import forms

# from .forms import CarForm

def get_car(request):
    cars = Car.objects.all().order_by('id')
    context = {'cars': cars}
    return render(request, 'car/list.html', context)
def create_car(request):
    if request.method == 'POST':
        # Обязательно добавляем request.FILES вторым аргументом
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('car-list')
    else:
        form = CarForm()
    return render(request, 'car/create.html', {'form': form})



def update_car(request,pk):
    car = Car.objects.get(pk=pk)
    if request.method == 'POST':
        form=CarForm(request.POST,instance=car)
        if form.is_valid():
            form.save()
            return redirect('car-list')
    else:
        form=CarForm(instance=car)
    return render(request, 'car/update.html', {'form': form})






def delete_car(request,pk):
    car = Car.objects.get(pk=pk)
    if request.method == 'POST':
        car.delete()
        return redirect('car-list')
    else:


        return render(request, 'car/delete.html', {'car': car})



def get_cars(request,pk):
    car=Car.objects.get(pk=pk)
    context={
        'car':car
    }
    return render(request,'car/detail.html',context)


@login_required
def like_car(request,pk):
    car = get_object_or_404(Car, pk=pk)
    if request.user in car.likes.all():
        car.likes.remove(request.user)
    else:
        car.likes.add(request.user)
    return redirect('detail-cars', pk=pk)





@login_required
def profile(request):
    liked_cars=request.user.liked_cars.all()
    return render(request,'accounts/like_profile.html',{'liked_cars':liked_cars})