from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Organization, OrganizationMember
import random
import string

User = get_user_model()


def generate_invite_code():
    while True:
        code = ''.join(random.choices(string.ascii_uppercase + string.digits,k=8))

        if not Organization.objects.filter(invite_code=code).exists():
            return code


class MemberSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='user.email', read_only=True)
    full_name = serializers.CharField(source='user.full_name', read_only=True)

    class Meta:
        model = OrganizationMember
        fields = ('id', 'email', 'full_name', 'role', 'joined_at')
        read_only_fields = ('id', 'joined_at')


class OrganizationSerializer(serializers.ModelSerializer):
    owner_email = serializers.EmailField(source='owner.email', read_only=True)
    members_count = serializers.SerializerMethodField()

    class Meta:
        model = Organization
        fields = ('id', 'name', 'description','owner_email', 'invite_code','members_count', 'created_at')
        read_only_fields = ('id', 'invite_code', 'owner_email', 'created_at')

    def get_members_count(self, obj):
        return obj.members.count()

    def create(self, validated_data):
        user = self.context['request'].user
        
        validated_data['invite_code'] = generate_invite_code()
        validated_data['owner'] = user
        
        organization = super().create(validated_data)
        OrganizationMember.objects.create(organization=organization,user=user,role=OrganizationMember.Role.OWNER)
        
        return organization


class JoinOrganizationSerializer(serializers.Serializer):
    invite_code = serializers.CharField(max_length=10)

    def validate_invite_code(self, value):
        try:
            organization = Organization.objects.get(invite_code=value)
        except Organization.DoesNotExist:
            raise serializers.ValidationError("Galat invite code hai")

        user = self.context['request'].user
        if OrganizationMember.objects.filter(organization=organization,user=user).exists():
            raise serializers.ValidationError("Aap pehle se is organization ke member hain")
        return value

    def save(self):
        invite_code = self.validated_data['invite_code']
        organization = Organization.objects.get(invite_code=invite_code)
        user = self.context['request'].user 
        OrganizationMember.objects.create(organization=organization,user=user,role=OrganizationMember.Role.MEMBER)
        return organization


class UpdateMemberRoleSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = OrganizationMember
        fields = ('role',)