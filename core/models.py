from django.db import models
from django.contrib.auth.models import User


class Semester(models.Model):
    """Academic semester / term."""
    name = models.CharField(max_length=100, unique=True)          # e.g. "Fall 2025"
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return self.name


class Course(models.Model):
    """Subject / course offered in a semester."""
    code = models.CharField(max_length=20, unique=True)           # e.g. "CS101"
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name='courses')
    credits = models.PositiveIntegerField(default=3)

    class Meta:
        ordering = ['code']

    def __str__(self):
        return f"{self.code} – {self.name}"


class StudentProfile(models.Model):
    """Extended profile linked to Django's built-in User."""
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, default='')
    date_of_birth = models.DateField(null=True, blank=True)
    phone_number = models.CharField(max_length=20, blank=True, default='')
    address = models.TextField(blank=True, default='')
    guardian_name = models.CharField(max_length=150, blank=True, default='')
    guardian_contact = models.CharField(max_length=20, blank=True, default='')
    enrollment_date = models.DateField(auto_now_add=True)
    supervisor = models.BooleanField(default=False)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    courses = models.ManyToManyField(Course, blank=True, related_name='students')
    notes = models.TextField(blank=True, default='')

    class Meta:
        verbose_name = 'Student Profile'
        verbose_name_plural = 'Student Profiles'

    def __str__(self):
        return self.full_name


class Attendance(models.Model):
    """Daily attendance record per student."""
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='attendances')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    present = models.BooleanField(default=False)
    remarks = models.CharField(max_length=200, blank=True, default='')

    class Meta:
        unique_together = ('student', 'course', 'date')
        ordering = ['-date']

    def __str__(self):
        status = 'Present' if self.present else 'Absent'
        return f"{self.student.full_name} – {self.course.code} – {self.date} ({status})"


class Project(models.Model):
    """Course project submitted by a student."""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('submitted', 'Submitted'),
        ('graded', 'Graded'),
    ]
    GRADE_CHOICES = [
        ('A+', 'A+'), ('A', 'A'), ('A-', 'A-'),
        ('B+', 'B+'), ('B', 'B'), ('B-', 'B-'),
        ('C+', 'C+'), ('C', 'C'), ('C-', 'C-'),
        ('D', 'D'), ('F', 'F'),
        ('N/A', 'N/A'),
    ]

    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='projects')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    description = models.TextField()
    submission_date = models.DateField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    grade = models.CharField(max_length=5, choices=GRADE_CHOICES, default='N/A')
    feedback = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['-submission_date']

    def __str__(self):
        return f"{self.title} ({self.student.full_name})"


class AssessmentTest(models.Model):
    """Exam / test result for a student."""
    TEST_TYPE_CHOICES = [
        ('quiz', 'Quiz'),
        ('midterm', 'Midterm'),
        ('final', 'Final Exam'),
        ('assignment', 'Assignment'),
        ('lab', 'Lab Test'),
        ('other', 'Other'),
    ]

    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='assessments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assessments')
    test_name = models.CharField(max_length=200)
    test_type = models.CharField(max_length=20, choices=TEST_TYPE_CHOICES, default='quiz')
    score = models.DecimalField(max_digits=5, decimal_places=2)
    max_score = models.DecimalField(max_digits=5, decimal_places=2, default=100.00)
    date = models.DateField()
    remarks = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['-date']

    def percentage(self):
        if self.max_score > 0:
            return (self.score / self.max_score) * 100
        return 0

    def letter_grade(self):
        pct = self.percentage()
        if pct >= 90:
            return 'A'
        elif pct >= 80:
            return 'B'
        elif pct >= 70:
            return 'C'
        elif pct >= 60:
            return 'D'
        return 'F'

    def __str__(self):
        return f"{self.test_name} – {self.student.full_name} ({self.score}/{self.max_score})"


class BehavioralNote(models.Model):
    """Behavioural / pastoral notes kept by supervisor."""
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='behavioral_notes')
    note = models.TextField()
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    date = models.DateField(auto_now_add=True)
    is_positive = models.BooleanField(default=True)

    class Meta:
        ordering = ['-date']
        verbose_name = 'Behavioral Note'
        verbose_name_plural = 'Behavioral Notes'

    def __str__(self):
        return f"Note for {self.student.full_name} on {self.date}"


class GuardianContact(models.Model):
    """Parent / guardian contact information (separate from profile for extensibility)."""
    RELATIONSHIP_CHOICES = [
        ('parent', 'Parent'),
        ('guardian', 'Guardian'),
        ('sibling', 'Sibling'),
        ('other', 'Other'),
    ]
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='guardian_contacts')
    name = models.CharField(max_length=150)
    relationship = models.CharField(max_length=20, choices=RELATIONSHIP_CHOICES, default='parent')
    email = models.EmailField(blank=True, default='')
    phone = models.CharField(max_length=20)
    can_receive_sms = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Guardian Contact'
        verbose_name_plural = 'Guardian Contacts'

    def __str__(self):
        return f"{self.name} ({self.get_relationship_display()}) of {self.student.full_name}"
