from rest_framework.permissions import BasePermission
from .models import OrganizationMember


def get_member(user, organization):
    
    try:
        return OrganizationMember.objects.get(user=user,organization=organization)
    except OrganizationMember.DoesNotExist:
        return None


class IsOrganizationOwner(BasePermission):

    message = "Sirf organization owner yeh kar sakta hai"

    def has_object_permission(self, request, view, obj):
        member = get_member(request.user, obj)
        if not member:
            return False
        return member.role == OrganizationMember.Role.OWNER


class IsOrganizationManager(BasePermission):

    message = "Sirf Owner ya Manager yeh kar sakta hai"

    def has_object_permission(self, request, view, obj):
        member = get_member(request.user, obj)
        if not member:
            return False
        return member.role in [OrganizationMember.Role.OWNER,OrganizationMember.Role.MANAGER]


class IsOrganizationMember(BasePermission):

    message = "Aap is organization ke member nahi hain"

    def has_object_permission(self, request, view, obj):
        member = get_member(request.user, obj)
        return member is not None