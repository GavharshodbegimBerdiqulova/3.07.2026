from django.contrib import admin

# Register your models here.

from .models import Drug

@admin.register(Drug)
class DrugAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'quantity', 'expiry_date', 'desc']
    list_filter = ['quantity', 'created_at']
    search_fields = ['name', 'desc']
