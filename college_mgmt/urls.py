from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from apps.students import views as student_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', student_views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='base/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('students/', include('apps.students.urls')),
    path('faculty/', include('apps.faculty.urls')),
    path('courses/', include('apps.courses.urls')),
    path('attendance/', include('apps.attendance.urls')),
    path('marks/', include('apps.marks.urls')),
    path('fees/', include('apps.fees.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
