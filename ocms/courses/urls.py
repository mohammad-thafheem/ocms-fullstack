from django.urls import path
from .views import (
    CategoryListView, 
    CourseListView, 
    CourseDetailView, 
    InstructorCourseListView,
    InstructorCourseDetailView
)

urlpatterns = [
    
    path('categories/', CategoryListView.as_view(), name='category-list'), # [cite: 90]
    path('courses/', CourseListView.as_view(), name='course-list'), # [cite: 88]
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course-detail'), # [cite: 89]

    
    path('instructor/courses/', InstructorCourseListView.as_view(), name='instructor-course-list'), # [cite: 91]
    path('instructor/courses/<int:pk>/', InstructorCourseDetailView.as_view(), name='instructor-course-detail'),
]