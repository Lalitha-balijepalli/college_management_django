from django.urls import path
from . import views

urlpatterns = [
    path('', views.exam_list, name='exam_list'),
    path('add/', views.exam_create, name='exam_create'),
    path('<int:pk>/', views.exam_detail, name='exam_detail'),
    path('results/add/', views.result_create, name='result_create'),
    path('student/<int:pk>/', views.student_results, name='student_results'),
]
