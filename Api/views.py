
from django.shortcuts import render
from django.http import JsonResponse

def studentPage(request):
    students = {
        "id":1,
        "name":"jony",
    }
    return JsonResponse(students)
