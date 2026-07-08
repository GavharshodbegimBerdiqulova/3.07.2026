from django.urls import path
from .views import home, book_list, create_book

urlpatterns = [
    path('home/', home),
    path('book-list', book_list, name = 'book_list'),
    path('create-book', create_book, name = 'create_book')
]