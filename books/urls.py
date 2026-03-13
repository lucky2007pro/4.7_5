from django.urls import path
from .views import list_books, info_books

urlpatterns = [
    path('list_books', list_books),
    path('info_books', info_books),
]