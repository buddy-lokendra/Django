from django.urls import path
from .views import currDate,currTime
urlpatterns = [
    path('currDate/', currDate),
    path('currTime/', currTime),
]