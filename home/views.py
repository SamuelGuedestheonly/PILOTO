from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def index (request):
    return HttpResponse('pagina principal')

def sobre (request):
    return HttpResponse('sobre o sistema')