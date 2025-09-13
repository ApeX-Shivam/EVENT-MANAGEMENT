from django.db import models

# Create your models here.

class AdminUser(models.Model):
    name=models.CharField(max_length=100)
    password=models.CharField(max_length=500)
    email=models.EmailField(default="@gmail.com")

    
