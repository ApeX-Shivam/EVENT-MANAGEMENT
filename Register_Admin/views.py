from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.hashers import make_password
from . models import AdminUser
import json

# Create your views here.
ADMIN_PASS_KEY="#SRMCEM@PASSKEY"

def register_Admin(data):
    allAdmins=AdminUser.objects
    #Checking if all data exists 
    name,email=data.get('name'),data.get('email')
    password,passkey=data.get('password'),data.get('passkey')
    
    if not name or not email or not password or not passkey:
        return JsonResponse({ "status":"err","msg":"ALL FIELDS ARE REQUIRED"})
    
    #Checking if the pass key is valid or not
    if passkey!=ADMIN_PASS_KEY:
        return JsonResponse({"status":"err","msg":"INVALID PASSKEY"})
    
    #Checking if the Admin Already Exists in DATABASE
    if allAdmins.filter(name=name).exists():
        return JsonResponse({"status":"err","msg":"User Already Exist with the given username"})
    
    #Checking if the email already exists in database
    if allAdmins.filter(email=email).exists():
        return JsonResponse({"status":"err","msg":"Email Already Registered"})
    
    newAdmin=AdminUser(name=name,password=make_password(password),email=email)
    newAdmin.save()
    
    return JsonResponse({"status":"ok","msg":"User registered successfully"})
    
    
    



@csrf_exempt
def render_Register_Page(request):
    if request.method=='GET':
        return render(request,"register_admin_html.html")
        
    elif request.method=='POST':
        print("Inside the post...")
        data=json.loads(request.body)
        print("Register Request Came:",data)
        return register_Admin(data)
        
        
    
    return render(request,"register_admin_html.html")

    
