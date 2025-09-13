
from django.urls import path,include
from . views import on_Register_Student

urlpatterns = [
    path('',on_Register_Student)
    
    
]
