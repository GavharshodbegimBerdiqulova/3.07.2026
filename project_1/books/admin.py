from django.contrib import admin

# Register your models here.

from .models import Book

# admin.site.register(Book)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'description', 'price']
    list_filter = ['price']
    search_fields = ['title', 'author', 'description']

