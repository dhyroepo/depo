from tempfile import template

from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def homepage(request):
    return render(request= request,
                  template_name="home.html")

def about(request):
    return render(request=request,
                  template_name="about.html")

def faq(request):
    return render(request=request,
                  template_name="faq.html")

def resume(request):
    return render(request=request,
                  template_name="resume.html")

def gear(request):
    return render(request=request,
                  template_name="gear.html")

def contacts(request):
    return render(request=request,
                  template_name="contacts.html")