from rest_framework import serializers
from .models import Task, Category, Tag

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = 'all'

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = 'all'

class TaskShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'status', 'created_at']

class TaskDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)  # Вложенный сериализатор для полной информации
    tags = TagSerializer(many=True, read_only=True) # Вложенный для списка тегов

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True, required=False, allow_null=True
    )
    tags_ids = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(), source='tags', write_only=True, many=True, required=False
    )

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'created_at', 'category', 'tags', 'categore_id', 'tags_ids']