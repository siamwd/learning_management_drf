
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Teacher, Student, Course, Enrollment, Profile, Lesson, Assignment, Submission,Grade

class RegistrationSerializer(serializers.ModelSerializer):
    phone = serializers.CharField (max_length=15, required=True, write_only=True)
    first_name = serializers.CharField(max_length=100, required=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'phone', 'email', 'first_name', 'last_name']
        extra_kwargs = {'password': {'write_only': True},
                        'email': {'required': True},
                        'first_name': {'required': True},
                        'last_name': {'required': True}}
    def create(self, validated_data):
        phone = validated_data.pop('phone')
        first_name = validated_data.pop('first_name')

        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email'],
            first_name=first_name,
            last_name=validated_data['last_name']
            )
        Profile.objects.create(user=user, phone=phone)
        return user
class LoginSerializer(serializers.Serializer):
    phone = serializers.CharField(required=True, max_length=15)
    password = serializers.CharField( required=True, write_only=True)

class TeacherSerializer(serializers.ModelSerializer):

    class Meta:
        model = Teacher
        fields = '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Enrollment
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    enrollments = EnrollmentSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'phone_number', 'date_of_birth', 'is_active', 'enrollments']

class CourseSerializer(serializers.ModelSerializer):
    teacher_detail = TeacherSerializer(source='teacher', read_only=True)
    student_details = StudentSerializer(source='students', many=True, read_only=True)
    teacher_name = serializers.CharField(source='teacher.name', read_only=True)

    class Meta:
        model = Course
        fields = [
            'id',
            'name',
            'description',
            'teacher',
            'students',
            'is_active',
            'teacher_detail',
            'student_details',
            'teacher_name',
        ]
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'
class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'
class SubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Submission
        fields = '__all__'
class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = '__all__'