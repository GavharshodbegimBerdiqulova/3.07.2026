from django.contrib import admin

# Register your models here.
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'age', 'created_at']
    list_filter = ['age', 'created_at']
    search_fields = ['first_name', 'last_name']

