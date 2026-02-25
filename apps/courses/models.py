from django.db import models
from apps.students.models import Department
from apps.faculty.models import Faculty


class Course(models.Model):
    course_code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    credits = models.IntegerField(default=3)
    semester = models.IntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.course_code} - {self.name}"

    class Meta:
        ordering = ['course_code']


class CourseAssignment(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='assignments'
    )
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name='course_assignments'
    )
    academic_year = models.CharField(max_length=10)  # e.g., "2024-25"
    section = models.CharField(max_length=5, default='A')
    max_students = models.IntegerField(default=60)

    def __str__(self):
        return f"{self.course} | {self.faculty} | {self.academic_year}"

    class Meta:
        unique_together = ['course', 'faculty', 'academic_year', 'section']


class Enrollment(models.Model):
    student = models.ForeignKey(
        'students.Student',  # ✅ Correct format
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    course_assignment = models.ForeignKey(
        CourseAssignment,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    enrolled_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} -> {self.course_assignment.course}"

    class Meta:
        unique_together = ['student', 'course_assignment']