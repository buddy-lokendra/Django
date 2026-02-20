from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('browser/', views.homePageView, name='homePageView'),
    path('meta/', views.meta, name='meta'),
]