from django.urls import path
from . import views
urlpatterns = [
    path("students/", views.studentPage, name="students"),
    path("students/<int:pk>/", views.studentDetailView, name="studentdetailview")
]