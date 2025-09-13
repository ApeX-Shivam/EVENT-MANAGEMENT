from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.hashers import make_password,check_password
from . models import UserStudent
import json
# Create your views here.


def register_new_stud_if_needed(req):
    #
    data=json.loads(req.body)
    print(data)
    username,password,email=data.get('name'),data.get('password'),data.get('email')
    if not username or not password or not email:
        return JsonResponse({'status':'err','msg':'All Fields needed'})
    #Loading all the User_Students
    allStudents=UserStudent.objects
    #Checking if the username already exists in the database
    if allStudents.filter(name=username).exists():
        return JsonResponse({'status':'err','msg':'User Already Registered'})
    if allStudents.filter(email=email).exists():
        return JsonResponse({'status':'err','msg':'Email Already Registered'})
    
    
    #All Fields are good and new registration needed
    newStudent=UserStudent(name=username,email=email,password=make_password(password))
    newStudent.save()
    
    return JsonResponse({"status":"ok","msg":"User Registered Successfully"})
    


@csrf_exempt
def on_Register_Student(request):
    if request.method=='GET':
        return render(request,"register_student_html.html")
    
    #In case of the "POST" request
    if request.method=='POST':
        print("POST REQUEST IN REGISTER_STUDENT")
        return register_new_stud_if_needed(request)
    
    
    
