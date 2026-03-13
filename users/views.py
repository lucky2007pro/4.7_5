from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def profile(request):
    return render(request, 'profile.html')
def buyed_books(request):
    return render(request, 'buyed_books.html')
def home(request):
    return render(request, 'home.html')