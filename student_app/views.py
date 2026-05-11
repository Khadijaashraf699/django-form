from django.shortcuts import render
from .models import *

# Create your views here.
def student_form(request):
    message = ""
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        gender = request.POST.get('gender')

        Student.objects.create(
            full_name=full_name,
            email=email,
            age=age,
            gender=gender
        )
        message = "Your form has been submitted successfully!"
    
    return render(request, 'form.html', {'message': message})
