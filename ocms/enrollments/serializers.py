from rest_framework import serializers
from .models import Enrollment, LectureProgress
from courses.serializers import CourseListSerializer

class LectureProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = LectureProgress
        fields = ['id', 'enrollment', 'lecture', 'completed', 'completed_at']
        read_only_fields = ['enrollment', 'lecture', 'completed_at']

class EnrollmentSerializer(serializers.ModelSerializer):
   
    course_details = CourseListSerializer(source='course', read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'course_details', 'status', 'enrolled_at']
      
        read_only_fields = ['student', 'status', 'enrolled_at']

    def validate(self, attrs):
        
        request = self.context.get('request')
        course = attrs.get('course')
        
        if Enrollment.objects.filter(student=request.user, course=course).exists():
            raise serializers.ValidationError("You are already enrolled in this course.")
            
        return attrs