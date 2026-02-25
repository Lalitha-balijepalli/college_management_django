# College Management System - Django

A comprehensive web-based College Management System built with Django.

## Features

- **Dashboard** - Overview statistics and recent activity
- **Student Management** - Add, edit, view, delete students with profiles
- **Faculty Management** - Manage faculty profiles and assignments
- **Department Management** - Organize students and faculty by departments
- **Course Management** - Create courses and assign faculty
- **Enrollment** - Enroll students in courses
- **Attendance Tracking** - Mark and report attendance per course
- **Examinations** - Schedule exams and record results with auto-grading
- **Fee Management** - Define fee structures and record payments
- **Django Admin** - Full admin panel for superusers

## Setup Instructions

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py makemigrations
python manage.py migrate

# 3. Create superuser
python manage.py createsuperuser

# 4. Start server
python manage.py runserver
```

Open http://127.0.0.1:8000 and login.

## Project Structure

```
college_management/
├── manage.py
├── requirements.txt
├── college_management/       # Main project config
│   ├── settings.py
│   └── urls.py
├── apps/
│   ├── students/             # Student & Department management
│   ├── faculty/              # Faculty management
│   ├── courses/              # Courses & Enrollment
│   ├── attendance/           # Attendance tracking
│   ├── fees/                 # Fee structures & payments
│   └── exams/                # Exams & results
└── templates/                # HTML templates (Bootstrap 5)
```

## Grading System
- O (Outstanding): 90-100%
- A+ (Excellent): 80-89%
- A (Very Good): 70-79%
- B+ (Good): 60-69%
- B (Above Average): 50-59%
- C (Average): 40-49%
- F (Fail): Below 40%
