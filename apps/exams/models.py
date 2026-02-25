from django.db import models
from apps.students.models import Student
from apps.courses.models import Course


class Exam(models.Model):
    EXAM_TYPE_CHOICES = [
        ('internal1', 'Internal Exam 1'),
        ('internal2', 'Internal Exam 2'),
        ('midterm', 'Mid-Term Exam'),
        ('final', 'Final Exam'),
        ('practical', 'Practical Exam'),
        ('viva', 'Viva Voce'),
    ]
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPE_CHOICES)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='exams')
    academic_year = models.CharField(max_length=10)
    exam_date = models.DateField()
    total_marks = models.IntegerField()
    passing_marks = models.IntegerField()
    duration_minutes = models.IntegerField(default=180)
    venue = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.get_exam_type_display()} | {self.course} | {self.exam_date}"

    class Meta:
        ordering = ['-exam_date']


class ExamResult(models.Model):
    GRADE_CHOICES = [
        ('O', 'Outstanding (90-100)'),
        ('A+', 'Excellent (80-89)'),
        ('A', 'Very Good (70-79)'),
        ('B+', 'Good (60-69)'),
        ('B', 'Above Average (50-59)'),
        ('C', 'Average (40-49)'),
        ('F', 'Fail (<40)'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='exam_results')
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='results')
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2)
    grade = models.CharField(max_length=3, choices=GRADE_CHOICES, blank=True)
    is_absent = models.BooleanField(default=False)
    remarks = models.CharField(max_length=200, blank=True)

    def save(self, *args, **kwargs):
        if not self.is_absent:
            pct = (self.marks_obtained / self.exam.total_marks) * 100
            if pct >= 90: self.grade = 'O'
            elif pct >= 80: self.grade = 'A+'
            elif pct >= 70: self.grade = 'A'
            elif pct >= 60: self.grade = 'B+'
            elif pct >= 50: self.grade = 'B'
            elif pct >= 40: self.grade = 'C'
            else: self.grade = 'F'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} | {self.exam} | {self.marks_obtained}"

    class Meta:
        unique_together = ['student', 'exam']
        ordering = ['exam', 'student']
