from django.db import models

# Create your models here.

class Member(models.Model):

    firstname = models.CharField(max_length = 255)
    lastname = models.CharField(max_length = 255)
    email = models.EmailField()
    age = models.IntegerField()
    phoneNo = models.IntegerField(null= True)
    address = models.CharField(max_length=255 , null=True)
    doj = models.DateField(null=True)