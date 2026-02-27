from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Enrollment, LectureProgress
from .serializers import EnrollmentSerializer, LectureProgressSerializer
from courses.models import Course, Lecture


class IsStudent(permissions.BasePermission):
    def has_permission(self, request, view):
        
        return bool(request.user and request.user.is_authenticated and request.user.role == 'STUDENT')

class EnrollCourseView(generics.CreateAPIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsStudent]

    def perform_create(self, serializer):
       
        enrollment = serializer.save(student=self.request.user)
        
        
        lectures = Lecture.objects.filter(module__course=enrollment.course)
        progress_entries = [
            LectureProgress(enrollment=enrollment, lecture=lecture)
            for lecture in lectures
        ]
        LectureProgress.objects.bulk_create(progress_entries)

class MyCoursesListView(generics.ListAPIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsStudent]

    def get_queryset(self):
        
        return Enrollment.objects.filter(student=self.request.user)

class CourseProgressView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsStudent]

    def get(self, request, course_id):
      
        enrollment = get_object_or_404(Enrollment, student=request.user, course_id=course_id)
        progress_records = LectureProgress.objects.filter(enrollment=enrollment)
        
        total_lectures = progress_records.count()
        completed_lectures = progress_records.filter(completed=True).count()
        
        
        progress_percentage = 0
        if total_lectures > 0:
            progress_percentage = (completed_lectures / total_lectures) * 100

        serializer = LectureProgressSerializer(progress_records, many=True)
        
        return Response({
            "enrollment_status": enrollment.status,
            "progress_percentage": round(progress_percentage, 2),
            "completed_lectures": completed_lectures,
            "total_lectures": total_lectures,
            "lectures": serializer.data
        })

    def patch(self, request, course_id):
       
        lecture_id = request.data.get('lecture_id')
        if not lecture_id:
            return Response({"error": "lecture_id is required."}, status=status.HTTP_400_BAD_REQUEST)

        enrollment = get_object_or_404(Enrollment, student=request.user, course_id=course_id)
        progress = get_object_or_404(LectureProgress, enrollment=enrollment, lecture_id=lecture_id)

        
        progress.completed = True
        progress.completed_at = timezone.now()
        progress.save()

       
        total_lectures = LectureProgress.objects.filter(enrollment=enrollment).count()
        completed_lectures = LectureProgress.objects.filter(enrollment=enrollment, completed=True).count()

        if total_lectures > 0 and total_lectures == completed_lectures:
            enrollment.status = 'COMPLETED'
            enrollment.save()

        return Response({"message": "Lecture marked as completed.", "course_status": enrollment.status})