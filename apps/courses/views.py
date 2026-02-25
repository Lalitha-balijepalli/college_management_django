from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, CourseAssignment, Enrollment
from .forms import CourseForm, CourseAssignmentForm, EnrollmentForm


@login_required
def course_list(request):
    courses = Course.objects.select_related('department').all()
    return render(request, 'courses/list.html', {'courses': courses})


@login_required
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    assignments = course.assignments.select_related('faculty').all()
    return render(request, 'courses/detail.html', {'course': course, 'assignments': assignments})


@login_required
def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course created!')
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'courses/form.html', {'form': form, 'title': 'Add Course'})


@login_required
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated!')
            return redirect('course_detail', pk=pk)
    else:
        form = CourseForm(instance=course)
    return render(request, 'courses/form.html', {'form': form, 'title': 'Edit Course'})


@login_required
def enrollment_list(request):
    enrollments = Enrollment.objects.select_related('student', 'course_assignment__course').all()
    return render(request, 'courses/enrollments.html', {'enrollments': enrollments})


@login_required
def enrollment_create(request):
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student enrolled successfully!')
            return redirect('enrollment_list')
    else:
        form = EnrollmentForm()
    return render(request, 'courses/enrollment_form.html', {'form': form})
