from django.shortcuts import render
from empleados.models import Empleado

def home(request):
    empleados = Empleado.objects.all()
    return render(request, 'home.html', {'empleados': empleados})