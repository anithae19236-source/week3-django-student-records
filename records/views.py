
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Student
import json


def home(request):
    total_students = Student.objects.count()

    total_departments = Student.objects.values(
        'course'
    ).distinct().count()

    male_students = Student.objects.filter(
        gender__iexact='Male'
    ).count()

    female_students = Student.objects.filter(
        gender__iexact='Female'
    ).count()

    return render(request, 'records/index.html', {
        'total_students': total_students,
        'total_departments': total_departments,
        'male_students': male_students,
        'female_students': female_students
    })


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

    search_query = request.GET.get('search', '').strip()
    course_filter = request.GET.get('course', '')

    if search_query:
        students = students.filter(
            name__icontains=search_query
        ) | students.filter(
            email__icontains=search_query
        )

    if course_filter:
        students = students.filter(course=course_filter)

    courses = Student.objects.values_list(
        'course', flat=True
    ).distinct()

    total_students = Student.objects.count()

    return render(request, 'records/view-students.html', {
        'students': students,
        'courses': courses,
        'search_query': search_query,
        'course_filter': course_filter,
        'total_students': total_students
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


# Download Student Records as JSON
def download_students_json(request):
    students = list(
        Student.objects.values(
            'id',
            'name',
            'email',
            'age',
            'gender',
            'course'
        )
    )

    json_data = json.dumps(students, indent=4)

    response = HttpResponse(
        json_data,
        content_type='application/json'
    )

    response['Content-Disposition'] = (
        'attachment; filename="student_records.json"'
    )

    return response
