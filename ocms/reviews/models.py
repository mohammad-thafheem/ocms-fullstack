from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from courses.models import Course

class Review(models.Model):
    
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews') 
    
   
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    
    
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)]) 
    
    
    comment = models.TextField() # 
    created_at = models.DateTimeField(auto_now_add=True) # 

    class Meta:
      
        constraints = [
            models.UniqueConstraint(fields=['student', 'course'], name='unique_student_course_review') 
        ]

    def __str__(self):
        return f"Review by {self.student.email} for {self.course.title} ({self.rating}/5)"