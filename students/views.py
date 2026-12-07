from django.shortcuts import render
from django.http import HttpResponse

def studentPage(request):
    return HttpResponse("hi there this is the students page")