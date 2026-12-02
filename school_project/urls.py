from django.contrib import admin
from django.urls import path
from students.views import home, about, student_list, student_detail, student_create, student_update, student_delete, course_list
from teachers.views import teacher_list, teacher_detail, teacher_create, teacher_update, teacher_delete

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('students/', student_list, name='student_list'),
    path('students/new/', student_create, name='student_create'),
    path('students/<int:id>/', student_detail, name='student_detail'),
    path('students/<int:id>/update/', student_update, name='student_update'),
    path('students/<int:id>/delete/', student_delete, name='student_delete'),
    path('courses/', course_list, name='course_list'),
    path('teachers/', teacher_list, name='teacher_list'),
    path('teachers/new/', teacher_create, name='teacher_create'),
    path('teachers/<int:id>/', teacher_detail, name='teacher_detail'),
    path('teachers/<int:id>/update/', teacher_update, name='teacher_update'),
    path('teachers/<int:id>/delete/', teacher_delete, name='teacher_delete'),
]