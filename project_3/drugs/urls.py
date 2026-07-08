from django.urls import path
from .views import drug_list, create_drug, home

urlpatterns = [
    path('home/', home),
    path("drug-list/", drug_list, name="drug_list"),
    path("create-drug/", create_drug, name="create_drug"),
]

