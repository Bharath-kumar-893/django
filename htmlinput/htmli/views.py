from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def product(request):
    mobile=int(request.GET['mobile'])
    keyboard=int(request.GET['keyboard'])
    mouse=int(request.GET['mouse'])
    price=mobile+keyboard+mouse
    return render(request,'result.html',{'mobileprice':mobile,'keyboardprice':keyboard,'mouseprice':mouse,'totalprice':price})