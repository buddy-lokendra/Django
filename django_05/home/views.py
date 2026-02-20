from django.shortcuts import render

# Create your views here.
def home(request):
    info = {
        'name': 'Lokendra Pandit',
        'email' : 'lokendra.pandit786@gmail.com',
        'phone': '9131599190',
        'year':2026
    }
    return render(request, 'home/home.html',info)