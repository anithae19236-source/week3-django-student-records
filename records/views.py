
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def home(request):
    return render(request, 'records/index.html')


def about(request):
    return render(request, 'records/about.html')


def contact(request):
    return render(request, 'records/contact.html')


def courses(request):
    return render(request, 'records/course.html')


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        course = request.POST.get('course')

        Student.objects.create(
            name=name,
            email=email,
            age=age,
            gender=gender,
            course=course
        )

        return redirect('view_students')

    return render(request, 'records/add-student.html')


def view_students(request):
    students = Student.objects.all()

    return render(request, 'records/view-students.html', {
        'students': students
    })


def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.gender = request.POST.get('gender')
        student.course = request.POST.get('course')

        student.save()

        return redirect('view_students')

    return render(request, 'records/edit-student.html', {
        'student': student
    })


def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()
        return redirect('view_students')

    return render(request, 'records/delete-student.html', {
        'student': student
    })