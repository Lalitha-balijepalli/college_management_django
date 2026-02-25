from django.db import models
from apps.students.models import Student
from apps.courses.models import CourseAssignment


class AttendanceRecord(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('excused', 'Excused')
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    course_assignment = models.ForeignKey(
        CourseAssignment,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='present'
    )

    remarks = models.CharField(
        max_length=200,
        blank=True
    )

    # ✅ FIXED HERE
    marked_by = models.ForeignKey(
        'faculty.Faculty',   # ✅ Correct format
        on_delete=models.SET_NULL,
        null=True
    )

    def __str__(self):
        return f"{self.student} | {self.course_assignment.course} | {self.date} | {self.status}"

    class Meta:
        unique_together = ['student', 'course_assignment', 'date']
        ordering = ['-date']