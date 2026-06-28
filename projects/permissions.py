from rest_framework.permissions import BasePermission
from organizations.models import OrganizationMember


def get_org_member(user, organization):
    try:
        return OrganizationMember.objects.get(user=user,organization=organization)
    except OrganizationMember.DoesNotExist:
        return None


class IsProjectOwnerOrManager(BasePermission):
    message = "Sirf Owner ya Manager yeh kar sakta hai"

    def has_object_permission(self, request, view, obj):
        member = get_org_member(request.user, obj.organization)
        if not member:
            return False
        return member.role in [OrganizationMember.Role.OWNER,OrganizationMember.Role.MANAGER]


class IsProjectMember(BasePermission):
    message = "Aap is organization ke member nahi hain"

    def has_object_permission(self, request, view, obj):
        member = get_org_member(request.user, obj.organization)
        return member is not None


class IsTaskAssigneeOrManager(BasePermission):
    message = "Aap ko yeh task update karne ki permission nahi"

    def has_object_permission(self, request, view, obj):
        member = get_org_member(request.user, obj.project.organization)
        if not member:
            return False
        if member.role in [OrganizationMember.Role.OWNER,OrganizationMember.Role.MANAGER]:
            return True
        return obj.assigned_to == request.user