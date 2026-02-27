from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from .models import Category, Course
from .serializers import CategorySerializer, CourseListSerializer, CourseDetailSerializer


class IsInstructor(permissions.BasePermission):
    def has_permission(self, request, view):
       
        return bool(request.user and request.user.is_authenticated and request.user.role == 'INSTRUCTOR')



class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]

class CourseListView(generics.ListAPIView):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseListSerializer
    permission_classes = [permissions.AllowAny]
    
    
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    
   
    filterset_fields = ['category', 'level'] 
    
    
    ordering_fields = ['price', 'created_at'] 
    search_fields = ['title', 'description']

   
    @method_decorator(cache_page(60 * 15))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

class CourseDetailView(generics.RetrieveAPIView):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseDetailSerializer
    permission_classes = [permissions.AllowAny]



class InstructorCourseListView(generics.ListCreateAPIView):
    serializer_class = CourseDetailSerializer
    permission_classes = [permissions.IsAuthenticated, IsInstructor]

    def get_queryset(self):
       
        return Course.objects.filter(instructor=self.request.user)

    def perform_create(self, serializer):
       
        serializer.save(instructor=self.request.user)

class InstructorCourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CourseDetailSerializer
    permission_classes = [permissions.IsAuthenticated, IsInstructor]

    def get_queryset(self):
        return Course.objects.filter(instructor=self.request.user)