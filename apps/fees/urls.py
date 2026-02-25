from django.urls import path
from . import views

urlpatterns = [
    path('', views.payment_list, name='payment_list'),
    path('structure/', views.fee_structure_list, name='fee_structure_list'),
    path('structure/add/', views.fee_structure_create, name='fee_structure_create'),
    path('pay/', views.payment_create, name='payment_create'),
    path('student/<int:pk>/', views.student_fees, name='student_fees'),
]
