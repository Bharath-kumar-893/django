from django.shortcuts import render,redirect,HttpResponse
from .models import datas

# Create your views here.
def home(request):
    mydata=datas.objects.all()
    if(mydata!=''):
        return render(request,"home.html",{'datas':mydata})
    else:
        return render(request,"home.html")

def addData(request):
    if request.method=="POST":
        name=request.POST['name']
        age=request.POST['age']
        contact=request.POST['contact']
        address=request.POST['address']
        mail=request.POST['mail']

        obj=datas()
        obj.name=name
        obj.age=age
        obj.contact=contact
        obj.address=address
        obj.mail=mail
        obj.save()
        mydata=datas.objects.all()
        return redirect('home')
    return render(request,"home.html")

def update(request,id):
    mydata=datas.objects.get(id=id)
    if request.method=="POST":
        name=request.POST['name']
        age=request.POST['age']
        contact=request.POST['contact']
        address=request.POST['address']
        mail=request.POST['mail']
        mydata.name=name
        mydata.age=age
        mydata.contact=contact
        mydata.address=address
        mydata.mail=mail
        mydata.save()
        return redirect('home')

    return render(request,'update.html',{'datas':mydata})

def delete(request,id):
    mydata=datas.objects.get(id=id)
    mydata.delete()
    return redirect('home')
    
    