from college_management.form_utils import BootstrapFormMixin
from django import forms
from .models import AttendanceRecord


class AttendanceForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = ['student', 'course_assignment', 'date', 'status', 'remarks', 'marked_by']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }


class BulkAttendanceForm(BootstrapFormMixin, forms.Form):
    course_assignment = forms.ModelChoiceField(queryset=None)
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    def __init__(self, *args, **kwargs):
        from apps.courses.models import CourseAssignment
        super().__init__(*args, **kwargs)
        self.fields['course_assignment'].queryset = CourseAssignment.objects.select_related('course', 'faculty')
