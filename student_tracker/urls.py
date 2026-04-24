from django.urls import path, include
from django.contrib import admin

from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # allauth
    path('accounts/', include('allauth.urls')),

    # public / app
    path('', views.home_view, name='home'),
    path('profile/', views.profile_view, name='profile'),
    path('attendance/', views.attendance_view, name='attendance'),
    path('projects/', views.projects_view, name='projects'),
    path('assessments/', views.assessments_view, name='assessments'),

    # supervisor
    path('supervisor/', views.supervisor_dashboard, name='supervisor_dashboard'),
    path('supervisor/student/<int:student_id>/', views.supervisor_student_detail, name='supervisor_student_detail'),
]
