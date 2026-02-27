from rest_framework import serializers
from .models import Category, Course, Module, Lecture

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'created_at']

class LectureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lecture
        fields = ['id', 'module', 'title', 'video_url', 'notes', 'order', 'duration']

class ModuleSerializer(serializers.ModelSerializer):
    
   
    lectures = LectureSerializer(source='lecture_set', many=True, read_only=True)

    class Meta:
        model = Module
        fields = ['id', 'course', 'title', 'order', 'lectures']

class CourseListSerializer(serializers.ModelSerializer):
   
    category_name = serializers.CharField(source='category.name', read_only=True)
    instructor_name = serializers.CharField(source='instructor.full_name', read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'price', 'level', 'category', 
            'category_name', 'instructor', 'instructor_name', 
            'is_published', 'created_at'
        ]

class CourseDetailSerializer(serializers.ModelSerializer):
    
    modules = ModuleSerializer(source='module_set', many=True, read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    instructor_name = serializers.CharField(source='instructor.full_name', read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'description', 'price', 'level', 
            'category', 'category_name', 'instructor', 'instructor_name', 
            'is_published', 'created_at', 'updated_at', 'modules'
        ]