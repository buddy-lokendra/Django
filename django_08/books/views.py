from django.shortcuts import render, redirect
from .models import Book
def landing(request):
    return render(request, 'books/landing.html')

def home(request):
    return render(request, 'books/home.html')

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})

def add_book(request):
    if request.method == "POST":
        Book.objects.create(
            bookname=request.POST['name'],
            bookprice=request.POST['price'],
            subject=request.POST['subject']
        )
        return redirect('book_list')
    return render(request, 'books/add_book.html')

def update_book(request, id):
    book = Book.objects.get(id=id)

    if request.method == "POST":
        book.bookname = request.POST['name']
        book.bookprice = request.POST['price']
        book.subject = request.POST['subject']
        book.save()
        return redirect('book_list')
    return render(request, 'books/update_book.html', {'book': book})

def delete_book(request, id):
    book = Book.objects.get(id=id)

    if request.method == "POST":
        book.delete()
        return redirect('book_list')
    return render(request, 'books/delete_book.html', {'book': book})
