from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import FeeStructure, FeePayment
from .forms import FeeStructureForm, FeePaymentForm
from apps.students.models import Student


@login_required
def fee_structure_list(request):
    structures = FeeStructure.objects.all()
    return render(request, 'fees/structure_list.html', {'structures': structures})


@login_required
def fee_structure_create(request):
    if request.method == 'POST':
        form = FeeStructureForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fee structure created!')
            return redirect('fee_structure_list')
    else:
        form = FeeStructureForm()
    return render(request, 'fees/structure_form.html', {'form': form})


@login_required
def payment_list(request):
    payments = FeePayment.objects.select_related('student', 'fee_structure').order_by('-payment_date')
    return render(request, 'fees/payment_list.html', {'payments': payments})


@login_required
def payment_create(request):
    if request.method == 'POST':
        form = FeePaymentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payment recorded!')
            return redirect('payment_list')
    else:
        form = FeePaymentForm()
    return render(request, 'fees/payment_form.html', {'form': form})


@login_required
def student_fees(request, pk):
    student = get_object_or_404(Student, pk=pk)
    payments = student.fee_payments.select_related('fee_structure').all()
    total_paid = sum(p.amount_paid for p in payments if p.status == 'paid')
    return render(request, 'fees/student_fees.html', {
        'student': student, 'payments': payments, 'total_paid': total_paid
    })
