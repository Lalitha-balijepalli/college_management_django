from django.contrib import admin
from .models import Course, CourseAssignment, Enrollment

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_code', 'name', 'department', 'credits', 'semester']
    list_filter = ['department', 'semester']
    search_fields = ['course_code', 'name']

@admin.register(CourseAssignment)
class CourseAssignmentAdmin(admin.ModelAdmin):
    list_display = ['course', 'faculty', 'academic_year', 'section']
    list_filter = ['academic_year', 'section']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course_assignment', 'enrolled_on']
