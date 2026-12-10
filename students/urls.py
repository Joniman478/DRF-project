from django.urls import path
from . import views
urlpatterns = [
    path("", views.studentPage, name="students"),  
]