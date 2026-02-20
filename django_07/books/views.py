from django.shortcuts import render
from books.models import Book
# Create your views here.

# ---------------- Insert Data into Database -------------------
def insertDate():
    book1 = Book(bookname='Python', bookprice=500, subject='Programming')
    book2 = Book(bookname='Django', bookprice=600, subject='Web Development')
    book3 = Book(bookname='Data Science', bookprice=700, subject='Data Analysis')
    book1.save()
    book2.save()
    book3.save()
# insertDate()

# ---------------- Fetch Data from Database -------------------
def home(request):
    # fetching data from database
    books = Book.objects.all()
    # fetching data with filter
    # books = Book.objects.filter(subject='Programming')
    # books = Book.objects.get(id=1)
    print(books)
    context = {
        'books': books
    }
    return render(request, 'books/home.html', context)