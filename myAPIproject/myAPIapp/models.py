from django.db import models

class studentModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    age=models.CharField(max_length=100, null=True)
    department=models.CharField(max_length=100, null=True)

class teacherModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    age=models.CharField(max_length=100, null=True)
    department=models.CharField(max_length=100, null=True)
    contactnumber=models.CharField(max_length=100, null=True)
    address=models.TextField(null=True)

class employeModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    age=models.CharField(max_length=100, null=True)
    department=models.CharField(max_length=100, null=True)
    contactnumber=models.CharField(max_length=100, null=True)
    address=models.TextField(null=True)
class doctorModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    age=models.CharField(max_length=100, null=True)
    specialist=models.CharField(max_length=100, null=True)
    contactnumber=models.CharField(max_length=100, null=True)
    address=models.TextField(null=True)

    




# Create your models here.
