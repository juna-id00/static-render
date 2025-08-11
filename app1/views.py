from django.http import HttpResponse
from django.shortcuts import render
from django.template.context_processors import request


def home(request):
    return HttpResponse("hello")

def login(request):
    return render(request,'login.html')
def index(request):
    return render(request,'index.html')
def register(request):
    return render(request,'register.html')
def nav_bar(request):
    return render(request,'nav_bar.html')
def example(request):
    return render(request,'hi.html')