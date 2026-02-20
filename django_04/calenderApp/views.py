from django.shortcuts import render
from django.http import HttpResponse
from calendar import HTMLCalendar
# Create your views here.

def calendar(request, year = 2026, month=2):
    cal = HTMLCalendar().formatmonth(year, month)
    return HttpResponse(cal)
