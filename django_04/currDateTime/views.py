from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
# Create your views here.


def currDate(request):
    now = datetime.now()
    html = f"<html><body><center><h1>Current Date : {now.date().strftime('%d-%m-%Y')}    </h1></center></body></html>"
    return HttpResponse(html)   


def currTime(request):
    now = datetime.now()
    html = f"<html><body><center><h1>Current Time : {now.time().strftime('%H:%M:%S')}</h1></center></body></html>"
    return HttpResponse(html)      