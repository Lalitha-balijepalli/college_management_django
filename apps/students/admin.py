from django.contrib import admin
from .models import Department, Student

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'created_at']
    search_fields = ['name', 'code']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'first_name', 'last_name', 'department', 'year_of_study', 'status']
    list_filter = ['department', 'year_of_study', 'status', 'gender']
    search_fields = ['student_id', 'first_name', 'last_name', 'email']
    list_per_page = 25
