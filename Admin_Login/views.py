from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import json
import jwt 
import datetime
from Register_Admin.models import AdminUser
from django.contrib.auth.hashers import make_password,check_password
from django.views.decorators.csrf import csrf_exempt

SECRET_KEY='HASAH'
# Create your views here.
@csrf_exempt
def render_Admin_Login_Page(request):
    if request.method=='GET':
        return render(request,"admin_login_html.html")
    
    if request.method=='POST':
        data=json.loads(request.body)
        name,password=data.get('name'),data.get('password')
    
        #Checking if all data exists
        if not name or not password:
            return JsonResponse({"status":"err","msg":"ALL FIELDS ARE REQUIRED"})
        
        #Checking for the admin in database
        admin=None
        try:
            admin=AdminUser.objects.get(name=name)
        except Exception as e:
            return JsonResponse({"status":"err","msg":e.__str__()[:100]})
        
        if check_password(password,admin.password):
            payload={'name':name, 
                     'type':'admin',
                     'exp':datetime.datetime.utcnow() + datetime.timedelta(hours=1)
                     }
            token=jwt.encode(payload,SECRET_KEY,algorithm='HS256')
            return JsonResponse({"status":"ok","msg":"Redirecting to the next page",'token':token})
            
            
        
        return JsonResponse({"status":"err","msg":"Wrong username or password"})
        
        
