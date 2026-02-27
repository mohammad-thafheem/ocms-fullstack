from django.db import models
from django.conf import settings
from courses.models import Course, Lecture

class Enrollment(models.Model):
    STATUS_CHOICES = (
        ('ACTIVE', 'ACTIVE'), 
        ('COMPLETED', 'COMPLETED'), 
    )
    
    
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments') 
    
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments') 
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE') 
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
       
        constraints = [
            models.UniqueConstraint(fields=['student', 'course'], name='unique_student_course_enrollment') 
        ]

    def __str__(self):
        return f"{self.student.email} enrolled in {self.course.title}"

class LectureProgress(models.Model):
    
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='lecture_progress')
    
    
    lecture = models.ForeignKey(Lecture, on_delete=models.CASCADE)
    
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True) 

    class Meta:
       
        indexes = [
            models.Index(fields=['enrollment', 'lecture']),
        ]

    def __str__(self):
        return f"Progress for Lecture: {self.lecture.title} - Completed: {self.completed}"