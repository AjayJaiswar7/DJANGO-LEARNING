from django.db import models

# Create your models here.

class Employee(models.Model):
    firstName = models.CharField(max_length=100)
    lastName = models.CharField(max_length=100)
    salary = models.FloatField()
    email = models.EmailField()
    