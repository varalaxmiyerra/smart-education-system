from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.
class Trainer(models.Model):
    trainer_id = models.CharField(max_length=20, unique=True, default='TRN001')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    experience = models.TextField()
    password = models.CharField(max_length=100, default='password123')
    
    def __str__(self):
        return str(self.name)

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True, default='STD001')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    enrolled_courses = models.ManyToManyField('Course', blank=True)
    password = models.CharField(max_length=100, default='password123')
    
    def __str__(self):
        return str(self.name)

class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    image_url = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return str(self.name)

class Material(models.Model):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to='materials/')
    related_course = models.ForeignKey(Course, on_delete=models.CASCADE)
    upload_date = models.DateTimeField(default=timezone.now)
    approved = models.BooleanField(default=False)
    
    def __str__(self):
        return str(self.title)

class Video(models.Model):
    title = models.CharField(max_length=100)
    video_link = models.URLField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    
    def __str__(self):
        return str(self.title)

class Notification(models.Model):
    message = models.TextField()
    recipient_group = models.CharField(max_length=20, choices=[
        ('trainers', 'Trainers'),
        ('students', 'Students'),
        ('all', 'All Users'),
    ])
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return str(self.message[:50])

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Message from {self.name}"


class Attendance(models.Model):
    ATTENDANCE_STATUS = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
    ]
    
    user_type = models.CharField(max_length=10, choices=[('student', 'Student'), ('trainer', 'Trainer')])
    user_id = models.CharField(max_length=20)  # Either student_id or trainer_id
    user_name = models.CharField(max_length=100)
    date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=10, choices=ATTENDANCE_STATUS, default='present')
    course = models.ForeignKey('Course', on_delete=models.CASCADE, null=True, blank=True)
    marked_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user_name} - {self.date} - {self.status}"
    
    class Meta:
        unique_together = ('user_id', 'date', 'course')
        ordering = ['-date']
