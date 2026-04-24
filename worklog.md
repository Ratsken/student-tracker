---
Task ID: 1
Agent: Main Agent
Task: Scaffold Django 6 Student Attendance & Assessment Tracker

Work Log:
- Created Django 6 project with `django-admin startproject` and `core` app
- Installed dependencies: django, django-allauth, django-tailwind, django-unfold, Pillow
- Configured settings.py with all apps, auth backends, allauth settings, tailwind config, django-unfold admin
- Initialized Tailwind CSS theme app (v4 standalone), installed and built CSS
- Created expanded models: Semester, Course, StudentProfile, Attendance, Project, AssessmentTest, BehavioralNote, GuardianContact
- Created signals for auto-creating StudentProfile on User creation
- Built views: profile, attendance, projects, assessments, supervisor_dashboard, supervisor_student_detail
- Configured URLs with allauth accounts and app routes
- Set up django-unfold admin with ModelAdmin classes for all 8 models
- Created 7 Tailwind templates: base.html, profile.html, attendance.html, projects.html, assessments.html, supervisor_dashboard.html, supervisor_student_detail.html
- All templates are mobile-first with responsive navigation bar
- Created superuser (admin/Admin123!) and marked as supervisor
- Ran makemigrations, migrate, and verified server starts cleanly

Stage Summary:
- Project at /home/z/my-project/download/student_tracker/
- Virtual environment at /home/z/my-project/download/student_tracker/venv/
- All 8 models registered in django-unfold admin
- Admin credentials: admin / Admin123!
- To run: `cd /home/z/my-project/download/student_tracker && source venv/bin/activate && python manage.py runserver`
