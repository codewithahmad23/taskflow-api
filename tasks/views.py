from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Task, Comment
from .serializers import TaskSerializer, CommentSerializer
from projects.permissions import IsTaskAssigneeOrManager


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'priority', 'project', 'assigned_to']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'due_date', 'priority']
    ordering = ['-created_at']

    def get_queryset(self):
        return Task.objects.filter(project__organization__members__user=self.request.user).select_related(
            'project', 'assigned_to', 'created_by'
        ).prefetch_related('comments')

    def update(self, request, *args, **kwargs):
        task = self.get_object()
        if not IsTaskAssigneeOrManager().has_object_permission(request, self, task):
            return Response(
                {"error": "Aap ko yeh task update karne ki permission nahi"},status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        task = self.get_object()
        from projects.permissions import IsProjectOwnerOrManager
        if not IsProjectOwnerOrManager().has_object_permission(request, self, task.project):
            return Response({"error": "Sirf Owner ya Manager task delete kar sakta hai"},status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)

    @action(detail=True, methods=['post'], url_path='comments')
    def add_comment(self, request, pk=None):
        task = self.get_object()
        serializer = CommentSerializer( data=request.data,context={'request': request})
        if serializer.is_valid():
            serializer.save(task=task)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['delete'], url_path='comments/(?P<comment_id>[^/.]+)')
    def delete_comment(self, request, pk=None, comment_id=None):
        task = self.get_object()
        try:
            comment = task.comments.get(pk=comment_id)
        except Comment.DoesNotExist:
            return Response({"error": "Comment nahi mila"},status=status.HTTP_404_NOT_FOUND)
        if comment.author != request.user:
            return Response({"error": "Sirf apna comment delete kar sakte ho"},status=status.HTTP_403_FORBIDDEN)

        comment.delete()
        return Response({"message": "Comment delete ho gaya"},status=status.HTTP_200_OK)
