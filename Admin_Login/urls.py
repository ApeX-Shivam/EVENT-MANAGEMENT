
from django.urls import path,include
from . views import *

urlpatterns = [
    path('', render_Admin_Login_Page)
]
