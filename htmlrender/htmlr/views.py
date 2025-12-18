from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return render(request,'home.html',{'Name':'MUGU ON WHEELS'})

def search(request):
    return render(request,'search.html')