from django.shortcuts import render, redirect

from .models import Product

from django.http import HttpResponse

def home(request):
    return render(request, 'index.html')


def car_list(request):
    # books =  select * from books
    cars = Product.objects.all() # read_all
    return render(request, 'car_list.html', context = {'cars' : cars})



def create_car(request):
    if request.method == "POST":
        model = request.POST.get("model")
        brand = request.POST.get("brand")
        color = request.POST.get("color")
        year = request.POST.get("year")
        price = request.POST.get("price")
        mileage = request.POST.get("mileage")
        transmission = request.POST.get("transmission")
        desc = request.POST.get("desc")

        Product.objects.create(
            model = model,
            brand = brand,
            color = color,
            year = year,
            price = price,
            mileage = mileage,
            transmission = transmission,
            desc = desc,
        )

        return redirect("car_list")

    return render(request, "car_create.html")

