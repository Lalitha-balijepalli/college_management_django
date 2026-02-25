from django.contrib import admin
from .models import Exam, ExamResult

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['exam_type', 'course', 'academic_year', 'exam_date', 'total_marks']
    list_filter = ['exam_type', 'academic_year']

@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    list_display = ['student', 'exam', 'marks_obtained', 'grade', 'is_absent']
    list_filter = ['grade', 'is_absent', 'exam']
