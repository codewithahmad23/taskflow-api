from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Task, Comment

User = get_user_model()


class CommentSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(source='author.email',read_only=True)
    author_name = serializers.CharField(source='author.full_name',read_only=True)

    class Meta:
        model = Comment
        fields = (
            'id', 'content',
            'author_email', 'author_name',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'author_email', 'author_name', 'created_at', 'updated_at')

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)


class TaskSerializer(serializers.ModelSerializer):
    created_by_email = serializers.EmailField(source='created_by.email',read_only=True)
    assigned_to_email = serializers.EmailField(source='assigned_to.email',read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = (
            'id', 'title', 'description',
            'status', 'priority',
            'assigned_to', 'assigned_to_email',
            'created_by_email',
            'due_date',
            'comments_count', 'comments',
            'created_at', 'updated_at'
        )
        read_only_fields = (
            'id', 'created_by_email',
            'assigned_to_email',
            'created_at', 'updated_at'
        )

    def get_comments_count(self, obj):
        return obj.comments.count()

    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)