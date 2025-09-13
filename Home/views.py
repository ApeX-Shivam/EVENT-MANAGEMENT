from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
# Create your views here.

def render_Home_Page(request):
    return render(request,"home_page_html.html")
    