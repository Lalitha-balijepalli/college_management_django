from django.db import models
from apps.students.models import Student


class FeeStructure(models.Model):
    FEE_TYPE_CHOICES = [
        ('tuition', 'Tuition Fee'),
        ('library', 'Library Fee'),
        ('lab', 'Laboratory Fee'),
        ('sports', 'Sports Fee'),
        ('exam', 'Examination Fee'),
        ('hostel', 'Hostel Fee'),
        ('transport', 'Transport Fee'),
        ('other', 'Other'),
    ]
    fee_type = models.CharField(max_length=20, choices=FEE_TYPE_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    academic_year = models.CharField(max_length=10)
    due_date = models.DateField()
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.get_fee_type_display()} - {self.academic_year} - ₹{self.amount}"

    class Meta:
        ordering = ['academic_year', 'fee_type']


class FeePayment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('online', 'Online Transfer'),
        ('cheque', 'Cheque'),
        ('dd', 'Demand Draft'),
    ]
    STATUS_CHOICES = [('paid', 'Paid'), ('pending', 'Pending'), ('partial', 'Partial'), ('waived', 'Waived')]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fee_payments')
    fee_structure = models.ForeignKey(FeeStructure, on_delete=models.CASCADE)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHOD_CHOICES)
    transaction_id = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='paid')
    receipt_number = models.CharField(max_length=50, unique=True)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student} | {self.fee_structure} | {self.amount_paid}"

    class Meta:
        ordering = ['-payment_date']
