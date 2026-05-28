from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def admin_dashboard(request):
    return render(request, 'dashboard/admin_dashboard.html')

def faculty_dashboard(request):
    return render(request, 'dashboard/faculty_dashboard.html')

def student_dashboard(request):
    return render(request, 'dashboard/student_dashboard.html')