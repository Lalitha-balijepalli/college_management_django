from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from .models import Student, Department
from .forms import StudentForm, DepartmentForm
from apps.faculty.models import Faculty
from apps.courses.models import Course, Enrollment
from apps.fees.models import FeePayment


@login_required
def dashboard(request):
    students = Student.objects.filter(status='active').count()
    faculty = Faculty.objects.filter(is_active=True).count()
    departments = Department.objects.count()
    courses = Course.objects.filter(is_active=True).count()
    recent_students = Student.objects.order_by('-enrollment_date')[:5]
    dept_stats = Department.objects.annotate(student_count=Count('student')).order_by('-student_count')[:5]
    context = {
        'total_students': students,
        'total_faculty': faculty,
        'total_departments': departments,
        'total_courses': courses,
        'recent_students': recent_students,
        'dept_stats': dept_stats,
    }
    return render(request, 'base/dashboard.html', context)


@login_required
def student_list(request):
    q = request.GET.get('q', '')
    dept = request.GET.get('dept', '')
    status = request.GET.get('status', '')
    students = Student.objects.select_related('department')
    if q:
        students = students.filter(
            Q(first_name__icontains=q) | Q(last_name__icontains=q) |
            Q(student_id__icontains=q) | Q(email__icontains=q)
        )
    if dept:
        students = students.filter(department__id=dept)
    if status:
        students = students.filter(status=status)
    departments = Department.objects.all()
    return render(request, 'students/list.html', {
        'students': students, 'departments': departments,
        'q': q, 'selected_dept': dept, 'selected_status': status
    })


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    enrollments = student.enrollments.select_related('course_assignment__course').all()
    fee_payments = student.fee_payments.select_related('fee_structure').all()[:5]
    exam_results = student.exam_results.select_related('exam__course').all()[:10]
    attendance = student.attendance_records.all()
    total_attendance = attendance.count()
    present_attendance = attendance.filter(status='present').count()
    attendance_pct = round((present_attendance / total_attendance) * 100, 1) if total_attendance > 0 else 0
    return render(request, 'students/detail.html', {
        'student': student, 'enrollments': enrollments,
        'fee_payments': fee_payments, 'exam_results': exam_results,
        'attendance_pct': attendance_pct, 'total_attendance': total_attendance,
        'present_attendance': present_attendance
    })


@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/form.html', {'form': form, 'title': 'Add Student'})


@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_detail', pk=pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/form.html', {'form': form, 'title': 'Edit Student', 'student': student})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'students/confirm_delete.html', {'student': student})


@login_required
def department_list(request):
    departments = Department.objects.annotate(student_count=Count('student')).all()
    return render(request, 'students/department_list.html', {'departments': departments})


@login_required
def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department created!')
            return redirect('department_list')
    else:
        form = DepartmentForm()
    return render(request, 'students/department_form.html', {'form': form, 'title': 'Add Department'})
