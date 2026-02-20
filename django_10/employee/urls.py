from django.urls import path
from employee import views

urlpatterns = [
    path('employee/',views.employee_form,name='employee_form'),
]