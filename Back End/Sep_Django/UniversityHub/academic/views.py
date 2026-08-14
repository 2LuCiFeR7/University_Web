#from urllib import request 
import email

from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Course, Student
from .forms import StudentForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponseForbidden
from django.http import JsonResponse
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import CourseSerializer, StudentSerializer


def home(request):
    courses = Course.objects.count()
    students = Student.objects.count()
    return render(
        request,
        'home.html',
        {
            'page_title': 'University Hub',
            'course_count': courses,
            'student_count': students,
        }
    )


def hello_world(request):
    #This returns raw text, not HTML
    return HttpResponse("Welcome to University Hub")

def course_list(request):
    all_courses = Course.objects.all()
    context = {
        'courses': all_courses,
        'page_title': 'Available Courses'
    }
    return render(request, 'academic/course_list.html', context)

def student_create(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():

            # get login fields safely
            username = request.POST.get('username', '') . strip()
            password = request.POST.get('password', '') .strip()
            email = request.POST.get('email', '').strip()

            # validate login fields first
            if not username or not password or not email:
                return render(request, 'academic/student_form.html',{
                    'form': form,
                    'error': 'All login fields required'
                })


            # prevent duplicate username crash
            if User.objects.filter(username=username).exists():
                return render(request, 'academic/student_form.html',{
                'form': form,
                'error': 'Username already exists'
                })  

            # create user first
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )

            # THEN create student object
            student = form.save(commit=False)
            student.user = user
            student.save()

            form.save_m2m()

            return redirect('course_list')

    else:
        form = StudentForm()

    return render(request, 'academic/student_form.html',{'form': form})


def register_user(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request,'registration/register.html', {'form': form})     

@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(
        request,
        'academic/course_list.html',
        {'courses': courses, 'page_title': 'Available Courses'}
    )

# 2. Custom Permission Checks
# Define a check function: Returns True if user is a Staff member
def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin)
def delete_student(request, id):
    # Only Staff can reach this code
    student = Student.objects.get(id=id)
    if student.user:
        student.user.delete()
    else:
        student.delete()
    return redirect('course_list')

@login_required
def student_profile(request, id):
    profile = Student.objects.get(id=id)
    if request.user != profile.user:
        return HttpResponseForbidden('You are not authorized to view this profile.')
    return render(request, 'academic/student_profile.html', {'student': profile})


def api_course_list(request):
    # 1. Get data
    courses = Course.objects.all()
    
    # 2. Convert Python Objects to Dictionary (Serialization)
    # We cannot send Python objects directly over the internet.
    data = {
        'count': courses.count(),
        'results': list(courses.values('name', 'code', 'credits'))
    }
    
    # 3. Return JSON Response (Not HTML)
    return JsonResponse(data)


# This ONE class handles GET (lists), GET (details), POST, PUT, and DELETE
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated]

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]