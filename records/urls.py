
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('courses/', views.courses, name='courses'),
    path('add-student/', views.add_student, name='add_student'),
    path('view-students/', views.view_students, name='view_students'),

    path('download-students-json/', views.download_students_json, name='download_students_json'),

    path('edit-student/<int:student_id>/', views.edit_student, name='edit_student'),
    path('delete-student/<int:student_id>/', views.delete_student, name='delete_student'),
]
