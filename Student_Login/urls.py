
from django.urls import path,include
from . views import on_Student_Login

urlpatterns = [
    path('',on_Student_Login)
]
