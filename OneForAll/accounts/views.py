from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.contrib import messages

User = get_user_model()


def register_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')

        if User.objects.filter(username=username).exists():

            messages.error(request, 'Username already exists')

            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role
        )

        user.save()

        messages.success(request, 'Registration Successful')

        return redirect('login')

    return render(request, 'accounts/register.html')


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.role == 'ADMIN':
                return redirect('admin_dashboard')

            elif user.role == 'FACULTY':
                return redirect('faculty_dashboard')

            elif user.role == 'STUDENT':
                return redirect('student_dashboard')

        else:

            messages.error(request, 'Invalid Username or Password')

    return render(request, 'accounts/login.html')


def logout_view(request):

    logout(request)

    return redirect('login')