from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from apps.students import views as core_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', core_views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='base/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('students/', include('apps.students.urls')),
    path('faculty/', include('apps.faculty.urls')),
    path('courses/', include('apps.courses.urls')),
    path('attendance/', include('apps.attendance.urls')),
    path('fees/', include('apps.fees.urls')),
    path('exams/', include('apps.exams.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
