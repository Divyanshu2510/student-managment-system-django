
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


# READ: Display all students
def student_list(request):

    students = Student.objects.all()

    return render(request, 'students/student_list.html', {
        'students': students
    })


# CREATE: Add a new student
def add_student(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        city = request.POST.get('city')

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            city=city
        )

        return redirect('student_list')

    return render(request, 'students/add_student.html')


# UPDATE: Edit student details
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.city = request.POST.get('city')

        student.save()

        return redirect('student_list')

    return render(request, 'students/edit_student.html', {
        'student': student
    })


# DELETE: Delete a student
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.delete()

    return redirect('student_list')
