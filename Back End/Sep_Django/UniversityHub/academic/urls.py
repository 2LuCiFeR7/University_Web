from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from . import views

# 1. Create a Router
router = DefaultRouter()

# 2. Register ViewSets
# 'courses' is the URL prefix
router.register(r'courses', views.CourseViewSet)
router.register(r'students', views.StudentViewSet)

urlpatterns = [
    path('', views.home, name='home'),
    path('hello/', views.hello_world, name='hello'),
    path('courses/', views.course_list, name='course_list'),
    path('register-student/', views.student_create, name='student_create'),
    path('register/', views.register_user, name='register'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),
    path('profile/<int:id>/', views.student_profile, name='student_profile'),
    path('api/', include(router.urls)),
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
]
 