from rest_framework import serializers  
from .models import Department, Course, Student

# 1. Department Serializer
class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'
        # '__all__' is a shortcut to include all fields in the model.

# 2. Course Serializer
class CourseSerializer(serializers.ModelSerializer):
    # Nested Serializer: instead of just showing the Dept ID, we can show the Dept Name by being clever here.
    # For now, we jsut show the ID.
    class Meta:
        model = Course
        fields = ['id', 'name', 'code', 'credits', 'department', 'semester', 'syllabus']

# 3. Student Serializer
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'courses', 'profile_pic']