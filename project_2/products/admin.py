from django.contrib import admin

# Register your models here.
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['model', 'brand', 'color', 'price', 'mileage', 'desc']
    list_filter = ['brand', 'price', 'color']
    search_fields = ['model', 'brand', 'desc']

