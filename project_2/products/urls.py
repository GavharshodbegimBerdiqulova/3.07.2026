from django.urls import path 

from .views import home, car_list

urlpatterns = [
    path('home/', home),
    path('car-list', car_list)

]