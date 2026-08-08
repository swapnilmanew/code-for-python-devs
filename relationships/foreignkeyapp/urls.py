from django.urls import path
from . import views

urlpatterns = [
    # Department
    path("", views.department_list),
    path("department/add/", views.department_add),

    # Employee
    path("employees/", views.employee_list),
    path("employee/add/", views.employee_add),
]