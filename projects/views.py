from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Project
from .serializers import ProjectSerializer
from .permissions import IsProjectOwnerOrManager, IsProjectMember


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            organization__members__user=self.request.user
        ).select_related('organization', 'created_by')

    def update(self, request, *args, **kwargs):
        project = self.get_object()
        if not IsProjectOwnerOrManager().has_object_permission(request, self, project):
            return Response(
                {"error": "Sirf Owner ya Manager update kar sakta hai"},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        project = self.get_object()
        if not IsProjectOwnerOrManager().has_object_permission(request, self, project):
            return Response(
                {"error": "Sirf Owner ya Manager delete kar sakta hai"},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)