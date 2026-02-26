from django.shortcuts import render, redirect
from .models import Category, Car
from .forms import CategoryForm, CarForm

from django.http import HttpRequest



def index(request):
    categories = Category.objects.all()
    cars = Car.objects.all()
    context = {
        "categories" : categories,
        "cars": cars,
    }
    return render(request, 'app/index.html', context)


def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    else:
        form = CategoryForm()
        
    context = {'form' : form}
    return render(request, 'app/add_category.html', context)

def car_create(request: HttpRequest):
    if request.method == "POST":
        form = CarForm(request.POST,files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    else:
        form = CarForm()


    context = {'form' : form}
    return render(request, 'app/add_car.html', context)


def category_update(request: HttpRequest, pk):
    category = Category.objects.get(pk=pk)
    if request.method == "POST":
        form = CategoryForm(request.POST, files=request.FILES, instance=category)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    else: 
        form = CategoryForm(instance=category)
        
    context = {
        {"form": form}
    }
    return render(request, 'app/add_category.html', context)


def car_update(request: HttpRequest, pk):
    car = Car.objects.get(pk=pk)
    if request.method == 'POST':
        form = CarForm(request.POST, files=request.FILES,  instance=car)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    else:
        form = CarForm(instance=car)
        
    context = {
        {"form": form}
    }
    return render(request, 'app/add_car.html', context)



def category_delete(request: HttpRequest, pk):
    category = Category.objects.get(pk=pk)

    if request.method == 'POST':
        category.delete()
        return redirect('home')


def car_delete(request : HttpRequest, pk):
    car = Car.objects.get(pk=pk)
     
    if request.method == "POST":
        car.delete()
        return redirect('home')
