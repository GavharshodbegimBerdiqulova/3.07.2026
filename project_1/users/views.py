from django.shortcuts import render, redirect
from .models import User


def home(request):
    return render(request, "index.html")


def user_list(request):
    users = User.objects.all()
    return render(request, "user_list.html", {"users": users})


def create_user(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        age = request.POST.get("age")
        is_active = request.POST.get("is_active")

        User.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            age=age,
            is_active=bool(is_active),
        )

        return redirect("user_list")

    return render(request, "create_user.html")



    
