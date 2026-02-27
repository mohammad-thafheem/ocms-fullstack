from django.urls import path
from .views import AdminAnalyticsView, TopCoursesView

urlpatterns = [
   
    path('analytics/', AdminAnalyticsView.as_view(), name='admin-analytics'), # [cite: 100]
    
   
    path('top-courses/', TopCoursesView.as_view(), name='admin-top-courses'), # [cite: 101]
]