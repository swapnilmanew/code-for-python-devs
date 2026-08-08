from django.shortcuts import render, redirect
from .models import Department, Employee
# Create your views here.

def department_list(request):
    departments = Department.objects.all()
    return render(request,'department_list.html',{'departments' : departments})

def department_add(request):
    if request.method == 'POST':
      Department.objects.create(name=request.POST.get('name'))
      return redirect('/')
    return render(request,'department_add.html')

def employee_list(request):
    employees = Employee.objects.all()
    return render(request,'employee_list.html',{'employees': employees})

def employee_add(request):
    if request.method == 'POST':
        Employee.objects.create(
            name = request.POST.get('name'),
            salary = request.POST.get('salary'),
            department = Department.objects.get(id=request.POST.get('department'))
        )
        return redirect('/employees/')
    departments = Department.objects.all()
    return render(request,'employee_add.html',{'departments': departments})