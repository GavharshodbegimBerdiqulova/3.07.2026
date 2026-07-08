
from django.shortcuts import render, redirect
from .models import Drug


def home(request):
    return render(request, "index.html")


def drug_list(request):
    drugs = Drug.objects.all()
    return render(request, "drug_list.html", {"drugs": drugs})


def create_drug(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        desc = request.POST.get('desc')
        expiry_date = request.POST.get("expiry_date")

        Drug.objects.create(
            name=name,
            price=price,
            quantity=quantity,
            expiry_date=expiry_date,
            desc=desc,
        )

        return redirect("drug_list")

    return render(request, "create_drug.html")
    