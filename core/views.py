from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import (
    StudentProfile, Attendance, Course, Project,
    AssessmentTest, BehavioralNote, Semester,
)


@login_required
def home_view(request):
    """Landing page – redirect to profile if logged in."""
    return redirect('profile')


@login_required
def profile_view(request):
    """Student's own profile overview with summary cards."""
    profile = get_object_or_404(StudentProfile, user=request.user)
    active_semester = Semester.objects.filter(is_active=True).first()
    courses = profile.courses.filter(semester=active_semester) if active_semester else profile.courses.all()

    total_attendances = Attendance.objects.filter(student=profile, present=True).count()
    total_projects = Project.objects.filter(student=profile).count()
    total_assessments = AssessmentTest.objects.filter(student=profile).count()

    recent_attendances = Attendance.objects.filter(student=profile)[:5]
    recent_projects = Project.objects.filter(student=profile)[:5]
    recent_assessments = AssessmentTest.objects.filter(student=profile)[:5]

    context = {
        'profile': profile,
        'courses': courses,
        'total_attendances': total_attendances,
        'total_projects': total_projects,
        'total_assessances': total_assessments,
        'recent_attendances': recent_attendances,
        'recent_projects': recent_projects,
        'recent_assessments': recent_assessments,
    }
    return render(request, 'core/profile.html', context)


@login_required
def attendance_view(request):
    """Attendance records for the logged-in student."""
    profile = get_object_or_404(StudentProfile, user=request.user)
    attendances = Attendance.objects.filter(student=profile).select_related('course')
    courses = profile.courses.all()
    present_count = attendances.filter(present=True).count()
    total_count = attendances.count()
    attendance_rate = (present_count / total_count * 100) if total_count > 0 else 0

    context = {
        'profile': profile,
        'attendances': attendances,
        'courses': courses,
        'present_count': present_count,
        'total_count': total_count,
        'attendance_rate': round(attendance_rate, 1),
    }
    return render(request, 'core/attendance.html', context)


@login_required
def projects_view(request):
    """Project submissions for the logged-in student."""
    profile = get_object_or_404(StudentProfile, user=request.user)
    projects = Project.objects.filter(student=profile).select_related('course')

    context = {
        'profile': profile,
        'projects': projects,
    }
    return render(request, 'core/projects.html', context)


@login_required
def assessments_view(request):
    """Assessment / test results for the logged-in student."""
    profile = get_object_or_404(StudentProfile, user=request.user)
    assessments = AssessmentTest.objects.filter(student=profile).select_related('course')
    avg_score = 0
    if assessments.exists():
        avg_score = sum(a.percentage() for a in assessments) / assessments.count()

    context = {
        'profile': profile,
        'assessments': assessments,
        'avg_score': round(avg_score, 1),
    }
    return render(request, 'core/assessments.html', context)


# ── Supervisor views ────────────────────────────────────────────────

@login_required
def supervisor_dashboard(request):
    """Supervisor overview of all students."""
    if not request.user.profile.supervisor:
        messages.error(request, "You do not have supervisor access.")
        return redirect('profile')

    students = StudentProfile.objects.select_related('user').all()
    courses = Course.objects.select_related('semester').all()

    # Quick stats
    total_students = students.count()
    total_courses = courses.count()
    total_projects = Project.objects.count()
    avg_attendance = 0

    all_attendances = Attendance.objects.all()
    if all_attendances.exists():
        avg_attendance = all_attendances.filter(present=True).count() / all_attendances.count() * 100

    context = {
        'students': students,
        'courses': courses,
        'total_students': total_students,
        'total_courses': total_courses,
        'total_projects': total_projects,
        'avg_attendance': round(avg_attendance, 1),
    }
    return render(request, 'core/supervisor_dashboard.html', context)


@login_required
def supervisor_student_detail(request, student_id):
    """Detailed view of a single student (supervisor only)."""
    if not request.user.profile.supervisor:
        messages.error(request, "You do not have supervisor access.")
        return redirect('profile')

    student = get_object_or_404(StudentProfile, pk=student_id)
    attendances = Attendance.objects.filter(student=student).select_related('course')
    projects = Project.objects.filter(student=student).select_related('course')
    assessments = AssessmentTest.objects.filter(student=student).select_related('course')
    notes = BehavioralNote.objects.filter(student=student)

    present_count = attendances.filter(present=True).count()
    total_count = attendances.count()
    attendance_rate = (present_count / total_count * 100) if total_count > 0 else 0

    avg_score = 0
    if assessments.exists():
        avg_score = sum(a.percentage() for a in assessments) / assessments.count()

    context = {
        'student': student,
        'attendances': attendances,
        'projects': projects,
        'assessments': assessments,
        'notes': notes,
        'present_count': present_count,
        'total_count': total_count,
        'attendance_rate': round(attendance_rate, 1),
        'avg_score': round(avg_score, 1),
    }
    return render(request, 'core/supervisor_student_detail.html', context)
