from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Faculty
from .forms import FacultyForm


@login_required
def faculty_list(request):
    q = request.GET.get('q', '')
    faculty = Faculty.objects.select_related('department')
    if q:
        faculty = faculty.filter(
            Q(first_name__icontains=q) | Q(last_name__icontains=q) |
            Q(faculty_id__icontains=q) | Q(email__icontains=q)
        )
    return render(request, 'faculty/list.html', {'faculty_members': faculty, 'q': q})


@login_required
def faculty_detail(request, pk):
    faculty = get_object_or_404(Faculty, pk=pk)
    assignments = faculty.course_assignments.select_related('course').all()
    return render(request, 'faculty/detail.html', {'faculty': faculty, 'assignments': assignments})


@login_required
def faculty_create(request):
    if request.method == 'POST':
        form = FacultyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Faculty added successfully!')
            return redirect('faculty_list')
    else:
        form = FacultyForm()
    return render(request, 'faculty/form.html', {'form': form, 'title': 'Add Faculty'})


@login_required
def faculty_edit(request, pk):
    faculty = get_object_or_404(Faculty, pk=pk)
    if request.method == 'POST':
        form = FacultyForm(request.POST, request.FILES, instance=faculty)
        if form.is_valid():
            form.save()
            messages.success(request, 'Faculty updated successfully!')
            return redirect('faculty_detail', pk=pk)
    else:
        form = FacultyForm(instance=faculty)
    return render(request, 'faculty/form.html', {'form': form, 'title': 'Edit Faculty', 'faculty': faculty})


@login_required
def faculty_delete(request, pk):
    faculty = get_object_or_404(Faculty, pk=pk)
    if request.method == 'POST':
        faculty.delete()
        messages.success(request, 'Faculty deleted.')
        return redirect('faculty_list')
    return render(request, 'faculty/confirm_delete.html', {'faculty': faculty})
