from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (TeacherViewSet, StudentViewSet, CourseViewSet, EnrollmentViewSet, RegistrationViewSet, LoginView, ProfileViewSet, LessonViewSet, LessonDetailView, AssignmentViewSet, AssignmentDetailView, SubmissionViewSet, 
                              SubmissionDetailView, GradeViewSet, GradeDetailView )

router = DefaultRouter()
router.register('teachers', TeacherViewSet)
router.register('students', StudentViewSet)
router.register('courses', CourseViewSet)
router.register('enrollments', EnrollmentViewSet)
router.register('profile', ProfileViewSet)
urlpatterns = [
    path('', include(router.urls)),
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegistrationViewSet.as_view(), name='register'),
    path('lessons/', LessonViewSet.as_view(), name='lessons'),
    path('lessons/<int:pk>/', LessonDetailView.as_view(), name='lesson-detail'),
    path('assignments/', AssignmentViewSet.as_view(), name='assignments'),      
    path('assignments/<int:pk>/', AssignmentDetailView.as_view(), name='assignment-detail'),
    path('submissions/', SubmissionViewSet.as_view(), name='submissions'),
    path('submissions/<int:pk>/', SubmissionDetailView.as_view(), name='submission-detail'),
    path('grades/', GradeViewSet.as_view(), name='grades'),
    path('grades/<int:pk>/', GradeDetailView.as_view(), name='grade-detail'),
]