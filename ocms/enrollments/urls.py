from django.urls import path
from .views import EnrollCourseView, MyCoursesListView, CourseProgressView

urlpatterns = [
   
    path('enroll/', EnrollCourseView.as_view(), name='enroll-course'), 
    
    
    path('my-courses/', MyCoursesListView.as_view(), name='my-courses-list'), 
    
   
    path('course/<int:course_id>/progress/', CourseProgressView.as_view(), name='course-progress'), 
]