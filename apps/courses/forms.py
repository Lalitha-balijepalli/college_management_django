from college_management.form_utils import BootstrapFormMixin
from django import forms
from .models import Course, CourseAssignment, Enrollment


class CourseForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course_code', 'name', 'description', 'department', 'credits', 'semester', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class CourseAssignmentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = CourseAssignment
        fields = ['course', 'faculty', 'academic_year', 'section', 'max_students']


class EnrollmentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'course_assignment']
