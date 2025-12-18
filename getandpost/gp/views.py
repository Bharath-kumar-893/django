from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def register(request):
    name=request.POST['name']
    Password=request.POST['pass']
    Address=request.POST['add']
    email=request.POST['mail']
    return render(request,'output.html',{'name':name,'pass':Password,'add':Address,'mail':email})