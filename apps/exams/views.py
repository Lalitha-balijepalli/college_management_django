from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Exam, ExamResult
from .forms import ExamForm, ExamResultForm
from apps.students.models import Student


@login_required
def exam_list(request):
    exams = Exam.objects.select_related('course').order_by('-exam_date')
    return render(request, 'exams/list.html', {'exams': exams})


@login_required
def exam_detail(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    results = exam.results.select_related('student').order_by('-marks_obtained')
    passed = results.filter(grade__in=['O', 'A+', 'A', 'B+', 'B', 'C']).count()
    failed = results.filter(grade='F').count()
    absent = results.filter(is_absent=True).count()
    return render(request, 'exams/detail.html', {
        'exam': exam, 'results': results, 'passed': passed, 'failed': failed, 'absent': absent
    })


@login_required
def exam_create(request):
    if request.method == 'POST':
        form = ExamForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Exam created!')
            return redirect('exam_list')
    else:
        form = ExamForm()
    return render(request, 'exams/form.html', {'form': form, 'title': 'Schedule Exam'})


@login_required
def result_create(request):
    if request.method == 'POST':
        form = ExamResultForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Result saved!')
            return redirect('exam_list')
    else:
        form = ExamResultForm()
    return render(request, 'exams/result_form.html', {'form': form})


@login_required
def student_results(request, pk):
    student = get_object_or_404(Student, pk=pk)
    results = student.exam_results.select_related('exam__course').order_by('-exam__exam_date')
    return render(request, 'exams/student_results.html', {'student': student, 'results': results})
