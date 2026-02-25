"""
Run this to populate the database with sample data:
  python manage.py shell < seed_data.py
"""
import os, sys, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management.settings')
django.setup()

from django.contrib.auth.models import User
from apps.students.models import Department, Student
from apps.faculty.models import Faculty
from apps.courses.models import Course, CourseAssignment, Enrollment
from datetime import date

print("Creating departments...")
depts = []
for code, name in [('CS', 'Computer Science'), ('EC', 'Electronics'), ('ME', 'Mechanical Engineering'), ('CE', 'Civil Engineering'), ('MB', 'Management & Business')]:
    d, _ = Department.objects.get_or_create(code=code, defaults={'name': name, 'description': f'Department of {name}'})
    depts.append(d)
    print(f"  {d}")

print("Creating faculty...")
faculty_data = [
    ('FAC001', 'Rajesh', 'Kumar', 'rajesh@college.edu', '+91-9000000001', 'M', date(1975, 5, 15), 'hod', 'Ph.D. Computer Science', 20, date(2004, 7, 1), 85000, 0),
    ('FAC002', 'Priya', 'Sharma', 'priya@college.edu', '+91-9000000002', 'F', date(1982, 8, 20), 'assistant_professor', 'M.Tech', 10, date(2014, 7, 1), 55000, 1),
    ('FAC003', 'Amit', 'Singh', 'amit@college.edu', '+91-9000000003', 'M', date(1978, 3, 10), 'associate_professor', 'Ph.D. Electronics', 18, date(2006, 7, 1), 70000, 0),
]
faculty_list = []
for fid, fn, ln, email, phone, gender, dob, desig, qual, exp, join, sal, dept_idx in faculty_data:
    f, _ = Faculty.objects.get_or_create(faculty_id=fid, defaults={
        'first_name': fn, 'last_name': ln, 'email': email, 'phone': phone,
        'gender': gender, 'date_of_birth': dob, 'address': 'College Campus, City',
        'department': depts[dept_idx], 'designation': desig, 'qualification': qual,
        'experience_years': exp, 'joining_date': join, 'salary': sal
    })
    faculty_list.append(f)
    print(f"  {f}")

print("Creating students...")
students_data = [
    ('STU001', 'Arjun', 'Patel', 'arjun@student.edu', '+91-8000000001', 'M', date(2002, 4, 12), 0, 3),
    ('STU002', 'Anjali', 'Reddy', 'anjali@student.edu', '+91-8000000002', 'F', date(2003, 7, 22), 0, 2),
    ('STU003', 'Rahul', 'Gupta', 'rahul@student.edu', '+91-8000000003', 'M', date(2002, 1, 5), 1, 3),
    ('STU004', 'Sneha', 'Nair', 'sneha@student.edu', '+91-8000000004', 'F', date(2003, 11, 30), 0, 2),
    ('STU005', 'Vikram', 'Joshi', 'vikram@student.edu', '+91-8000000005', 'M', date(2002, 9, 15), 1, 1),
]
student_list = []
for sid, fn, ln, email, phone, gender, dob, dept_idx, yr in students_data:
    s, _ = Student.objects.get_or_create(student_id=sid, defaults={
        'first_name': fn, 'last_name': ln, 'email': email, 'phone': phone,
        'gender': gender, 'date_of_birth': dob, 'address': 'Student Housing, City',
        'department': depts[dept_idx], 'year_of_study': 2, 'enrollment_date': date(2022, 8, 1)
    })
    student_list.append(s)
    print(f"  {s}")

print("Creating courses...")
courses_data = [
    ('CS101', 'Introduction to Programming', 0, 4, 1),
    ('CS201', 'Data Structures', 0, 4, 2),
    ('CS301', 'Database Management', 0, 3, 3),
    ('EC101', 'Digital Electronics', 2, 4, 1),
    ('MB101', 'Business Management', 4, 3, 1),
]
course_list = []
for code, name, dept_idx, credits, sem in courses_data:
    c, _ = Course.objects.get_or_create(course_code=code, defaults={
        'name': name, 'department': depts[dept_idx], 'credits': credits, 'semester': sem
    })
    course_list.append(c)
    print(f"  {c}")

print("Creating course assignments...")
ca, _ = CourseAssignment.objects.get_or_create(
    course=course_list[0], faculty=faculty_list[0], academic_year='2024-25', section='A',
    defaults={'max_students': 60}
)
ca2, _ = CourseAssignment.objects.get_or_create(
    course=course_list[1], faculty=faculty_list[1], academic_year='2024-25', section='A',
    defaults={'max_students': 60}
)

print("Enrolling students...")
for s in student_list[:3]:
    Enrollment.objects.get_or_create(student=s, course_assignment=ca)
for s in student_list[1:4]:
    Enrollment.objects.get_or_create(student=s, course_assignment=ca2)

print("\n✅ Seed data created! Login at /admin/ with superuser credentials.")
print("   If no superuser: python manage.py createsuperuser")
