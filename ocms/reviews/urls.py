from django.urls import path
from .views import CourseReviewListCreateView, MyReviewsListView

urlpatterns = [
   
    path('courses/<int:course_id>/reviews/', CourseReviewListCreateView.as_view(), name='course-reviews'),
    
   
    path('reviews/my/', MyReviewsListView.as_view(), name='my-reviews'),
]