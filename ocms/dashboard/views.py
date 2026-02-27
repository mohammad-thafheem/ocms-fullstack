from rest_framework import permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.db.models import Count
from django.core.cache import cache
from django_redis import get_redis_connection
from courses.models import Course
from enrollments.models import Enrollment

User = get_user_model()


class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
       
        return bool(request.user and request.user.is_authenticated and request.user.role == 'ADMIN')

class AdminAnalyticsView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdmin]

    def get(self, request):
       
        users_count = cache.get("admin:users:count")
        courses_count = cache.get("admin:courses:count")
        enrollments_count = cache.get("admin:enrollments:count")

        
        ttl = 60 * 10 

       
        if users_count is None:
            users_count = User.objects.count()
            cache.set("admin:users:count", users_count, ttl)
        
        if courses_count is None:
            courses_count = Course.objects.count()
            cache.set("admin:courses:count", courses_count, ttl)

        if enrollments_count is None:
            enrollments_count = Enrollment.objects.count()
            cache.set("admin:enrollments:count", enrollments_count, ttl)

        return Response({
            "total_users": users_count,
            "total_courses": courses_count,
            "total_enrollments": enrollments_count
        })

class TopCoursesView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdmin]

    def get(self, request):
       
        redis_conn = get_redis_connection("default")
        cache_key = "admin:top:courses" 
        
       
        if not redis_conn.exists(cache_key):
            
            top_courses = Course.objects.annotate(
                enrollment_count=Count('enrollments')
            ).order_by('-enrollment_count')[:5]

            
            for course in top_courses:
               
                redis_conn.zadd(cache_key, {course.title: course.enrollment_count})
            
           
            redis_conn.expire(cache_key, 60 * 15)

        
        top_courses_data = redis_conn.zrevrange(cache_key, 0, -1, withscores=True)
        
        
        results = [
            {"course_title": title.decode('utf-8'), "enrollments": int(score)}
            for title, score in top_courses_data
        ]

        return Response({"top_courses": results})