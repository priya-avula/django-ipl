from django.shortcuts import render
from django.http import HttpResponse
def captain(request):
    return HttpResponse("Rohith")
def vicecaptain(request):
    return HttpResponse("Hardhik")