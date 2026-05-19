from django.contrib import admin
from .models import Teacher, Student, Course, Enrollment, Profile, Lesson, Assignment, Submission, Grade

admin.site.register(Teacher)
admin.site.register(Lesson)
admin.site.register(Assignment)
admin.site.register(Submission)
admin.site.register(Grade)

class studentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'is_active')
admin.site.register(Student, studentAdmin)
admin.site.register(Profile)
admin.site.register(Course)
admin.site.register(Enrollment)

# Register your models here.
