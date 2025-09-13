
from django.urls import path,include
from .views import *

urlpatterns = [
    path('', render_Home_Page)
]
