from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def list_books(request):
    return render(request, 'list_books.html')

def info_books(request):
    return render(request, 'info_books.html')