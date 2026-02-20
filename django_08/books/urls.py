from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),        # 👈 DEFAULT PAGE
    path('home/', views.home, name='home'),         # 👈 OLD HOME SHIFTED
    path('books/', views.book_list, name='book_list'),
    path('add/', views.add_book, name='add_book'),
    path('update/<int:id>/', views.update_book, name='update_book'),
    path('delete/<int:id>/', views.delete_book, name='delete_book'),
]
