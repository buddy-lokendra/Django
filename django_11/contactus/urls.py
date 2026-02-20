from django.urls import path

from contactus import views

urlpatterns = [
    path('contactus/',views.contactus_form,name='contactus_form'),
    path('contactus/thankyou/',views.thank_you,name='thank_you'),
]