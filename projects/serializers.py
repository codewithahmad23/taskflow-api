from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Project

User = get_user_model()


class ProjectSerializer(serializers.ModelSerializer):
    created_by_email = serializers.EmailField(source='created_by.email',read_only=True)
    organization_name = serializers.CharField(source='organization.name',read_only=True)
    tasks_count = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = (
            'id', 'name', 'description', 'status',
            'organization', 'organization_name',
            'created_by_email', 'tasks_count',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_by_email', 'created_at', 'updated_at')

    def get_tasks_count(self, obj):
        return obj.tasks.count()

    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)