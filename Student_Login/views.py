from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.contrib.auth.hashers import check_password
from django.views.decorators.csrf import csrf_exempt
import json
import jwt
import datetime
from Register_Student.models import UserStudent
# Create your views here.


SECRET_KEY="HASAH"


#Function to handle login logic
def login_Student(request):
    #
    data=json.loads(request.body)
    print("USER LOGIN REQUEST...")
    username,password=data.get('name'),data.get('password')
    #
    #Checking if username and password exists
    if not username or not password:
        return JsonResponse({'status':'err','msg':'All fields are required'})
    
    #Fetching all the Students Registered until now
    allStudents=UserStudent.objects
    
    #Checking if the username  not exists
    if not allStudents.filter(name=username).exists():
        return JsonResponse({'status':'err','msg':'User not registered yet'})
    
    #If everything works fine
    try:
        password_saved=allStudents.get(name=username).password
    except Exception as e:
        return JsonResponse({'status':'err','msg':e.__str__()[:100]})
    
    #Checking if the right password is used
    if check_password(password,password_saved):
        payload={'name':username,
                 'type':'student',
                 'exp':datetime.datetime.utcnow() + datetime.timedelta(hours=1)
                 }
        token=jwt.encode(payload,SECRET_KEY,algorithm='HS256')
        return JsonResponse({'status':'ok','msg':'User Login Successful','token':token})
    
    else:
        return JsonResponse({'status':'err','msg':'Wrong Password'})
    
        


@csrf_exempt
def on_Student_Login(request):
    if request.method=="GET":
        return render(request,'student_login_html.html')
    
    if request.method=="POST":
        return login_Student(request)
