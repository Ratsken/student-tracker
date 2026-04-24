from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display

from .models import (
    Semester, Course, StudentProfile, Attendance,
    Project, AssessmentTest, BehavioralNote, GuardianContact,
)


@admin.register(Semester)
class SemesterAdmin(ModelAdmin):
    list_display = ('name', 'start_date', 'end_date', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)
    ordering = ('-start_date',)


@admin.register(Course)
class CourseAdmin(ModelAdmin):
    list_display = ('code', 'name', 'semester', 'credits')
    list_filter = ('semester',)
    search_fields = ('code', 'name')
    ordering = ('code',)


@admin.register(StudentProfile)
class StudentProfileAdmin(ModelAdmin):
    list_display = ('full_name', 'user', 'gender', 'supervisor', 'enrollment_date')
    list_filter = ('supervisor', 'gender', 'courses')
    search_fields = ('full_name', 'user__username', 'user__email')
    filter_horizontal = ('courses',)

    @display(description="Email", ordering="user__email")
    def get_email(self, obj):
        return obj.user.email


@admin.register(Attendance)
class AttendanceAdmin(ModelAdmin):
    list_display = ('student', 'course', 'date', 'present', 'remarks')
    list_filter = ('present', 'course', 'date')
    search_fields = ('student__full_name', 'course__code')
    date_hierarchy = 'date'
    ordering = ('-date',)


@admin.register(Project)
class ProjectAdmin(ModelAdmin):
    list_display = ('title', 'student', 'course', 'status', 'grade', 'submission_date', 'due_date')
    list_filter = ('status', 'grade', 'course')
    search_fields = ('title', 'student__full_name', 'course__code')
    ordering = ('-submission_date',)


@admin.register(AssessmentTest)
class AssessmentTestAdmin(ModelAdmin):
    list_display = ('test_name', 'student', 'course', 'test_type', 'score', 'max_score', 'date')
    list_filter = ('test_type', 'course', 'date')
    search_fields = ('test_name', 'student__full_name', 'course__code')
    date_hierarchy = 'date'
    ordering = ('-date',)


@admin.register(BehavioralNote)
class BehavioralNoteAdmin(ModelAdmin):
    list_display = ('student', 'is_positive', 'date', 'recorded_by')
    list_filter = ('is_positive', 'date')
    search_fields = ('student__full_name', 'note')
    date_hierarchy = 'date'
    ordering = ('-date',)


@admin.register(GuardianContact)
class GuardianContactAdmin(ModelAdmin):
    list_display = ('student', 'name', 'relationship', 'phone', 'email', 'can_receive_sms')
    list_filter = ('relationship', 'can_receive_sms')
    search_fields = ('name', 'student__full_name', 'phone', 'email')
