from college_management.form_utils import BootstrapFormMixin
from django import forms
from .models import Exam, ExamResult


class ExamForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Exam
        fields = ['exam_type', 'course', 'academic_year', 'exam_date', 'total_marks', 'passing_marks', 'duration_minutes', 'venue']
        widgets = {
            'exam_date': forms.DateInput(attrs={'type': 'date'}),
        }


class ExamResultForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = ExamResult
        fields = ['student', 'exam', 'marks_obtained', 'is_absent', 'remarks']
