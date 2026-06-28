from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Organization, OrganizationMember
from .serializers import (OrganizationSerializer,MemberSerializer,JoinOrganizationSerializer,UpdateMemberRoleSerializer)
from .permissions import IsOrganizationOwner, IsOrganizationManager


class OrganizationViewSet(viewsets.ModelViewSet):
    serializer_class = OrganizationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Organization.objects.filter(members__user=self.request.user)

    def update(self, request, *args, **kwargs):
        organization = self.get_object()
        if not IsOrganizationManager().has_object_permission(request, self, organization):
            return Response(
                {"error": "Sirf Owner ya Manager update kar sakta hai"},status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        organization = self.get_object()
        if not IsOrganizationOwner().has_object_permission(request, self, organization):
            return Response(
                {"error": "Sirf Owner delete kar sakta hai"},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)


    @action(detail=False, methods=['post'], url_path='join')
    def join(self, request):
        serializer = JoinOrganizationSerializer(
            data=request.data,
            context={'request': request}
        )
        if serializer.is_valid():
            organization = serializer.save()
            return Response(
                {
                    "message": f"Successfully join kar liya: {organization.name}",
                    "organization": OrganizationSerializer(organization).data
                },
                status=status.HTTP_200_OK
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['get'], url_path='members')
    def members(self, request, pk=None):
        organization = self.get_object()
        members = OrganizationMember.objects.filter(organization=organization)
        serializer = MemberSerializer(members, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'], url_path='members/(?P<member_id>[^/.]+)/role')
    def update_role(self, request, pk=None, member_id=None):
        organization = self.get_object()

        if not IsOrganizationOwner().has_object_permission(request, self, organization):
            return Response(
                {"error": "Sirf Owner role change kar sakta hai"},
                status=status.HTTP_403_FORBIDDEN
            )

        member = get_object_or_404(
            OrganizationMember,
            pk=member_id,
            organization=organization
        )
        serializer = UpdateMemberRoleSerializer(member,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Role update ho gaya"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['delete'], url_path='members/(?P<member_id>[^/.]+)/remove')
    def remove_member(self, request, pk=None, member_id=None):
        organization = self.get_object()

        if not IsOrganizationManager().has_object_permission(request, self, organization):
            return Response(
                {"error": "Sirf Owner ya Manager member remove kar sakta hai"},
                status=status.HTTP_403_FORBIDDEN
            )

        member = get_object_or_404(OrganizationMember,pk=member_id,organization=organization)

        if member.role == OrganizationMember.Role.OWNER:
            return Response(
                {"error": "Owner ko remove nahi kar sakte"},
                status=status.HTTP_400_BAD_REQUEST
            )

        member.delete()
        return Response(
            {"message": "Member successfully remove ho gaya"},
            status=status.HTTP_200_OK
        )
