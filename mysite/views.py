from django.http import HttpResponse
from django.shortcuts import render
from employees.models import Employee

def home(request):
    employees = Employee.objects.all() # Fetch all employee records
    print   (employees)  # Debugging line to print employee records to the console
    context={
        'employees': employees
    }
    return render(request, 'home.html', context)