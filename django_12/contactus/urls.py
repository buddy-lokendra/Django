from django.urls import path
from contactus import views

urlpatterns = [
    path('contact/', views.contactus_form, name='contactus_form'),    
    path('thankyou/', views.thankyou, name='contactus_thankyou'),
    ]