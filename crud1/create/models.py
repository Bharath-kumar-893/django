from django.db import models

# Create your models here.

class datas(models.Model):
    name=models.CharField(max_length=20,default="")
    age=models.IntegerField(default="")
    contact=models.IntegerField(default="")
    address=models.CharField(max_length=50,default="")
    mail=models.CharField(max_length=20,default="")


