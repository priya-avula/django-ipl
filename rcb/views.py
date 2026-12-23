from django.shortcuts import render
from django.http import HttpResponse
def captain(request):
    return HttpResponse("Virat Kohli")
def vicecaptain(request):
    return HttpResponse("ABD")
