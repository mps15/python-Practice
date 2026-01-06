from django.db import models

# Create your models here.


class member (models.Model):

    firstName = models.CharField(max_length = 255)
    lastName = models.CharField(max_length = 255) 


class students (models.Model):

    firstName = models.CharField(max_length = 255)
    middleName = models.CharField(max_length= 255)
    lastName = models.CharField(max_length = 255)

    age = models.IntegerField(null=True)

    phoneNumber = models.BigIntegerField(null=True)

    

    


