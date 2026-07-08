from django.shortcuts import render, redirect
from .models import Book
from django.http import HttpResponse



# def home(request):
#     return Httpresponse('Books Home Page')

def home(request):
    return render(request, 'index.html')


def book_list(request):
    # books =  select * from books
    books = Book.objects.all() # read_all
    return render(request, 'book_list.html', context = {'books' : books})

    # for i in books:
    #     print(i.title, i.description)
    # return HttpResponse(books)



def create_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        description = request.POST.get('description')
        price = request.POST.get('price')
        published_date = request.POST.get('published_date')
        genre = request.POST.get('genre')

        print('Price: ', repr(price))
        print(request.POST.get("published_date"))

        Book.objects.create(title = title, description = description, price = price , author = author, genre = genre, published_date = published_date)
        
        return redirect("book_list") 
    return render (request, 'book_create.html')

