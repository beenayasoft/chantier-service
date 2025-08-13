from rest_framework import serializers
from .models import Site, SiteMember


class SiteSerializer(serializers.ModelSerializer):
    progress_percentage = serializers.ReadOnlyField(source='overall_progress')
    
    class Meta:
        model = Site
        fields = [
            'id', 'number', 'name', 'description', 'address',
            'client_id', 'source_opportunity_id',
            'status', 'planned_start_date', 'planned_end_date', 
            'actual_start_date', 'actual_end_date', 'overall_progress',
            'progress_percentage', 'project_manager', 'site_supervisor',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')


class SiteMemberSerializer(serializers.ModelSerializer):
    user_full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = SiteMember
        fields = [
            'id', 'site', 'user', 'user_full_name', 'role',
            'is_active', 'start_date', 'end_date', 'created_at'
        ]
        read_only_fields = ('id', 'created_at')
    
    def get_user_full_name(self, obj):
        return obj.user.get_full_name() or obj.user.username


class SiteListSerializer(serializers.ModelSerializer):
    progress_percentage = serializers.ReadOnlyField(source='overall_progress')
    
    class Meta:
        model = Site
        fields = [
            'id', 'number', 'name', 'client_id', 'status',
            'planned_start_date', 'planned_end_date', 'progress_percentage'
        ]