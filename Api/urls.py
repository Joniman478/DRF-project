from django.urls import path
from . import views
urlpatterns = [
    path("students/", views.studentPage, name="students"),
    path("students/<int:pk>/", views.studentDetailView, name="studentdetailview"),
    path("employees/", views.Employees.as_view(), name="employees"),
    path("employees/<int:pk>", views.EmployeeDetailPage.as_view())
]