from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from datetime import datetime

def currDateTime(request):
    now = datetime.now()
    # html = "<html><body><h1>Current Date and Time is: %s</h1></body></html>" % now
    html = f"<html><body><center><h1>Current Date : {now.date().strftime('%d-%m-%Y')}    </h1><h1>Current Time : {now.time().strftime('%H:%M:%S')}</h1></center></body></html>"
    return HttpResponse(html)