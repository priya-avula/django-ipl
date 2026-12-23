from django.shortcuts import render
from django.http import HttpResponse
def captain(request):
    return HttpResponse("MSD")

def vicecaptain(request):
    return HttpResponse("Raina")

