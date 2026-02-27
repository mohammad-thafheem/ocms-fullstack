from rest_framework import generics, permissions, filters
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from django.db.models import Avg
from django.shortcuts import get_object_or_404
from .models import Review
from .serializers import ReviewSerializer
from courses.models import Course
from enrollments.models import Enrollment


class IsStudent(permissions.BasePermission):
    def has_permission(self, request, view):
      
        return bool(request.user and request.user.is_authenticated and request.user.role == 'STUDENT')

class CourseReviewListCreateView(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer
    
   
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['rating', 'created_at']
    ordering = ['-created_at'] 

    def get_permissions(self):
       
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated(), IsStudent()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        
        course_id = self.kwargs['course_id']
        return Review.objects.filter(course_id=course_id)

    def list(self, request, *args, **kwargs):
      
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        
        course_id = self.kwargs['course_id']
        
        avg_rating = Review.objects.filter(course_id=course_id).aggregate(Avg('rating'))['rating__avg']

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
            response.data['average_rating'] = round(avg_rating, 1) if avg_rating else 0
            return response

        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'average_rating': round(avg_rating, 1) if avg_rating else 0,
            'results': serializer.data
        })

    def perform_create(self, serializer):
        course_id = self.kwargs['course_id']
        course = get_object_or_404(Course, id=course_id)
        student = self.request.user

        
        if not Enrollment.objects.filter(student=student, course=course).exists():
            raise ValidationError("You must be enrolled in this course to leave a review.")

       
        if Review.objects.filter(student=student, course=course).exists():
            raise ValidationError("You have already reviewed this course.")

       
        serializer.save(student=student, course=course)

class MyReviewsListView(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated, IsStudent]
    
    def get_queryset(self):
       
        return Review.objects.filter(student=self.request.user).order_by('-created_at')