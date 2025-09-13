
from django.urls import path,include

urlpatterns = [
    path('home/',include('Home.urls')),
    path('',include('Home.urls')),
    path('admin_login/',include('Admin_Login.urls')),
    path('register_admin/',include('Register_Admin.urls')),
    path('student_login/',include('Student_Login.urls')),
    path('register_student/',include('Register_Student.urls')),
    
    
]
