from rest_framework import serializers
from .models import Phase, Task, TaskDependency


class TaskSerializer(serializers.ModelSerializer):
    duration_days = serializers.ReadOnlyField()
    is_delayed = serializers.ReadOnlyField()
    
    class Meta:
        model = Task
        fields = [
            'id', 'phase', 'name', 'description', 'start_date', 'end_date',
            'planned_start_date', 'planned_end_date', 'actual_start_date',
            'actual_end_date', 'status', 'priority', 'assigned_user',
            'estimated_hours', 'actual_hours', 'progress_percentage',
            'duration_days', 'is_delayed', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')


class TaskDependencySerializer(serializers.ModelSerializer):
    predecessor_name = serializers.CharField(source='predecessor.name', read_only=True)
    successor_name = serializers.CharField(source='successor.name', read_only=True)
    
    class Meta:
        model = TaskDependency
        fields = [
            'id', 'predecessor', 'successor', 'predecessor_name',
            'successor_name', 'dependency_type', 'lag_days', 'created_at'
        ]
        read_only_fields = ('id', 'created_at')


class PhaseSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    tasks_count = serializers.SerializerMethodField()
    completed_tasks = serializers.SerializerMethodField()
    duration_days = serializers.ReadOnlyField()
    
    class Meta:
        model = Phase
        fields = [
            'id', 'site', 'name', 'description', 'start_date', 'end_date',
            'planned_start_date', 'planned_end_date', 'actual_start_date',
            'actual_end_date', 'status', 'order', 'progress_percentage',
            'duration_days', 'tasks_count', 'completed_tasks', 'tasks',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def get_tasks_count(self, obj):
        return obj.tasks.count()
    
    def get_completed_tasks(self, obj):
        return obj.tasks.filter(status='completed').count()


class PhaseListSerializer(serializers.ModelSerializer):
    tasks_count = serializers.SerializerMethodField()
    completed_tasks = serializers.SerializerMethodField()
    
    class Meta:
        model = Phase
        fields = [
            'id', 'site', 'name', 'status', 'start_date', 'end_date',
            'progress_percentage', 'order', 'tasks_count', 'completed_tasks'
        ]
    
    def get_tasks_count(self, obj):
        return obj.tasks.count()
    
    def get_completed_tasks(self, obj):
        return obj.tasks.filter(status='completed').count()


class TaskListSerializer(serializers.ModelSerializer):
    phase_name = serializers.CharField(source='phase.name', read_only=True)
    assigned_user_name = serializers.SerializerMethodField()
    is_delayed = serializers.ReadOnlyField()
    
    class Meta:
        model = Task
        fields = [
            'id', 'phase', 'phase_name', 'name', 'status', 'priority',
            'start_date', 'end_date', 'assigned_user', 'assigned_user_name',
            'progress_percentage', 'is_delayed'
        ]
    
    def get_assigned_user_name(self, obj):
        if obj.assigned_user:
            return obj.assigned_user.get_full_name() or obj.assigned_user.username
        return None