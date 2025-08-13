from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Phase, Task, TaskDependency
from .serializers import (
    PhaseSerializer, PhaseListSerializer, TaskSerializer, 
    TaskListSerializer, TaskDependencySerializer
)


class PhaseViewSet(viewsets.ModelViewSet):
    queryset = Phase.objects.all()
    serializer_class = PhaseSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['site', 'status']
    ordering_fields = ['order', 'planned_start_date', 'planned_end_date']
    ordering = ['order']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PhaseListSerializer
        return PhaseSerializer
    
    def get_queryset(self):
        queryset = Phase.objects.prefetch_related('tasks')
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        return queryset
    
    @action(detail=False, methods=['post'])
    def reorder(self, request):
        phase_orders = request.data.get('phases', [])
        for item in phase_orders:
            Phase.objects.filter(id=item['id']).update(order=item['order'])
        return Response({'status': 'success'})


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['phase', 'status', 'priority', 'assigned_user']
    ordering_fields = ['planned_start_date', 'planned_end_date', 'priority', 'created_at']
    ordering = ['planned_start_date']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return TaskListSerializer
        return TaskSerializer
    
    def get_queryset(self):
        queryset = Task.objects.select_related('phase', 'assigned_user')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(phase__site_id=site_id)
        
        phase_id = self.request.query_params.get('phase_id', None)
        if phase_id:
            queryset = queryset.filter(phase_id=phase_id)
        
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search)
            )
        
        return queryset
    
    @action(detail=True, methods=['patch'])
    def update_progress(self, request, pk=None):
        task = self.get_object()
        progress = request.data.get('progress_percentage')
        if progress is not None:
            task.progress_percentage = min(max(0, progress), 100)
            if progress == 100:
                task.status = 'completed'
            elif progress > 0 and task.status == 'not_started':
                task.status = 'in_progress'
            task.save()
            return Response(TaskSerializer(task).data)
        return Response({'error': 'progress_percentage required'}, status=400)


class TaskDependencyViewSet(viewsets.ModelViewSet):
    queryset = TaskDependency.objects.all()
    serializer_class = TaskDependencySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['predecessor', 'successor', 'dependency_type']
    
    def get_queryset(self):
        queryset = TaskDependency.objects.select_related('predecessor', 'successor')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(
                predecessor__phase__site_id=site_id,
                successor__phase__site_id=site_id
            )
        
        return queryset
