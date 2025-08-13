from rest_framework import serializers
from .models import ResourceAllocation, TeamComposition, TeamMember


class ResourceAllocationSerializer(serializers.ModelSerializer):
    resource_name = serializers.ReadOnlyField()
    task_name = serializers.CharField(source='task.name', read_only=True)
    site_name = serializers.CharField(source='site.name', read_only=True)
    
    class Meta:
        model = ResourceAllocation
        fields = [
            'id', 'site', 'site_name', 'task', 'task_name', 'resource_type',
            'user', 'equipment_id', 'equipment_name', 'subcontractor_id',
            'subcontractor_name', 'start_date', 'end_date', 'is_active',
            'resource_name', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')


class TeamMemberSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()
    
    class Meta:
        model = TeamMember
        fields = [
            'id', 'team', 'user', 'user_name', 'role', 'is_leader',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def get_user_name(self, obj):
        return obj.user.get_full_name() or obj.user.username


class TeamCompositionSerializer(serializers.ModelSerializer):
    members_detail = TeamMemberSerializer(source='teammember_set', many=True, read_only=True)
    members_count = serializers.SerializerMethodField()
    
    class Meta:
        model = TeamComposition
        fields = [
            'id', 'name', 'description', 'standard_equipment_ids',
            'is_active', 'members_count', 'members_detail',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def get_members_count(self, obj):
        return obj.members.count()


class ResourceAllocationListSerializer(serializers.ModelSerializer):
    resource_name = serializers.ReadOnlyField()
    task_name = serializers.CharField(source='task.name', read_only=True)
    site_number = serializers.CharField(source='site.number', read_only=True)
    
    class Meta:
        model = ResourceAllocation
        fields = [
            'id', 'site', 'site_number', 'task', 'task_name',
            'resource_type', 'resource_name', 'start_date', 'end_date', 'is_active'
        ]


class TeamCompositionListSerializer(serializers.ModelSerializer):
    members_count = serializers.SerializerMethodField()
    
    class Meta:
        model = TeamComposition
        fields = [
            'id', 'name', 'description', 'members_count', 'is_active'
        ]
    
    def get_members_count(self, obj):
        return obj.members.count()