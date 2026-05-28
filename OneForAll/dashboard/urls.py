from django.urls import path
from .views import *

urlpatterns = [

    path('', home, name='home'),

    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),

    path('faculty-dashboard/', faculty_dashboard, name='faculty_dashboard'),

    path('student-dashboard/', student_dashboard, name='student_dashboard'),

]