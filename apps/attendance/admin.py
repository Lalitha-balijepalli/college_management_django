from django.contrib import admin
from .models import AttendanceRecord

@admin.register(AttendanceRecord)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'course_assignment', 'date', 'status']
    list_filter = ['date', 'status', 'course_assignment']
    search_fields = ['student__first_name', 'student__student_id']
