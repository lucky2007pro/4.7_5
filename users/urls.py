from django.urls import path
from .views import buyed_books, profile, home

urlpatterns = [
    path('buyed', buyed_books),
    path('profile', profile),
    path('', home),
]