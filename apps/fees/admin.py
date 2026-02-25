from django.contrib import admin
from .models import FeeStructure, FeePayment

@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ['fee_type', 'amount', 'academic_year', 'due_date']
    list_filter = ['fee_type', 'academic_year']

@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = ['receipt_number', 'student', 'fee_structure', 'amount_paid', 'payment_date', 'status']
    list_filter = ['status', 'payment_method']
    search_fields = ['receipt_number', 'student__first_name']
