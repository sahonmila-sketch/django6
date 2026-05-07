from django.shortcuts import render
from django.http import HttpResponse

def test(request):
    return HttpResponse('salem erko')

def test2(request):
    return HttpResponse('Salem Erko2')
    
def test3(request):
    return HttpResponse('Salem Erko3')

# Create your views here.
