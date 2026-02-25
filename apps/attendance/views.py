from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import AttendanceRecord
from .forms import AttendanceForm, BulkAttendanceForm
from apps.courses.models import CourseAssignment
from apps.students.models import Student


@login_required
def attendance_list(request):
    records = AttendanceRecord.objects.select_related('student', 'course_assignment__course').order_by('-date')[:100]
    return render(request, 'attendance/list.html', {'records': records})


@login_required
def mark_attendance(request):
    if request.method == 'POST':
        form = BulkAttendanceForm(request.POST)
        if form.is_valid():
            ca = form.cleaned_data['course_assignment']
            date = form.cleaned_data['date']
            enrollments = ca.enrollments.select_related('student')
            statuses = {}
            for enrollment in enrollments:
                status = request.POST.get(f'status_{enrollment.student.id}', 'absent')
                statuses[enrollment.student.id] = status
            for student_id, status in statuses.items():
                AttendanceRecord.objects.update_or_create(
                    student_id=student_id, course_assignment=ca, date=date,
                    defaults={'status': status}
                )
            messages.success(request, f'Attendance marked for {date}!')
            return redirect('attendance_list')
    else:
        form = BulkAttendanceForm()
    
    students = []
    ca_id = request.GET.get('ca')
    if ca_id:
        try:
            ca = CourseAssignment.objects.get(pk=ca_id)
            students = ca.enrollments.select_related('student').all()
            form.fields['course_assignment'].initial = ca
        except:
            pass
    return render(request, 'attendance/mark.html', {'form': form, 'students': students})


@login_required
def attendance_report(request):
    student_id = request.GET.get('student')
    course_id = request.GET.get('course')
    student = None
    report = {}
    if student_id:
        student = get_object_or_404(Student, pk=student_id)
        records = AttendanceRecord.objects.filter(student=student).select_related('course_assignment__course')
        for r in records:
            course_name = r.course_assignment.course.name
            if course_name not in report:
                report[course_name] = {'present': 0, 'absent': 0, 'late': 0, 'total': 0}
            report[course_name]['total'] += 1
            report[course_name][r.status] = report[course_name].get(r.status, 0) + 1
        for course_name in report:
            total = report[course_name]['total']
            present = report[course_name].get('present', 0)
            report[course_name]['percentage'] = round((present / total) * 100, 1) if total > 0 else 0
    students = Student.objects.filter(status='active').order_by('first_name')
    return render(request, 'attendance/report.html', {
        'student': student, 'report': report, 'students': students
    })
