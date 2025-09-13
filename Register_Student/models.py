from django.db import models

# Create your models here.
class UserStudent(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(default="@gmail.com")
    password=models.CharField(max_length=500)
    
    