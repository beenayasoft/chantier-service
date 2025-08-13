from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import ResourceAllocation, TeamComposition, TeamMember
from .serializers import (
    ResourceAllocationSerializer, ResourceAllocationListSerializer,
    TeamCompositionSerializer, TeamCompositionListSerializer,
    TeamMemberSerializer
)


class ResourceAllocationViewSet(viewsets.ModelViewSet):
    queryset = ResourceAllocation.objects.all()
    serializer_class = ResourceAllocationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['site', 'task', 'resource_type', 'is_active']
    ordering_fields = ['start_date', 'end_date', 'created_at']
    ordering = ['start_date']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ResourceAllocationListSerializer
        return ResourceAllocationSerializer
    
    def get_queryset(self):
        queryset = ResourceAllocation.objects.select_related('site', 'task', 'user')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        
        task_id = self.request.query_params.get('task_id', None)
        if task_id:
            queryset = queryset.filter(task_id=task_id)
        
        user_id = self.request.query_params.get('user_id', None)
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def conflicts(self, request):
        queryset = self.get_queryset().filter(is_active=True)
        conflicts = []
        
        for allocation in queryset:
            if allocation.resource_type == 'personnel' and allocation.user:
                overlapping = queryset.filter(
                    user=allocation.user,
                    start_date__lte=allocation.end_date,
                    end_date__gte=allocation.start_date
                ).exclude(id=allocation.id)
                
                if overlapping.exists():
                    conflicts.append({
                        'allocation': ResourceAllocationListSerializer(allocation).data,
                        'conflicts_with': ResourceAllocationListSerializer(overlapping, many=True).data
                    })
        
        return Response({'conflicts': conflicts})


class TeamCompositionViewSet(viewsets.ModelViewSet):
    queryset = TeamComposition.objects.all()
    serializer_class = TeamCompositionSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return TeamCompositionListSerializer
        return TeamCompositionSerializer
    
    def get_queryset(self):
        return TeamComposition.objects.prefetch_related('members', 'teammember_set__user')
    
    @action(detail=True, methods=['post'])
    def assign_to_site(self, request, pk=None):
        team = self.get_object()
        site_id = request.data.get('site_id')
        start_date = request.data.get('start_date')
        end_date = request.data.get('end_date')
        
        if not all([site_id, start_date, end_date]):
            return Response(
                {'error': 'site_id, start_date, and end_date are required'},
                status=400
            )
        
        allocations_created = []
        for member in team.teammember_set.all():
            allocation = ResourceAllocation.objects.create(
                site_id=site_id,
                resource_type='personnel',
                user=member.user,
                start_date=start_date,
                end_date=end_date,
                notes=f'Assigned as part of team: {team.name}'
            )
            allocations_created.append(allocation)
        
        return Response({
            'team': team.name,
            'allocations_created': len(allocations_created),
            'allocations': ResourceAllocationListSerializer(allocations_created, many=True).data
        })


class TeamMemberViewSet(viewsets.ModelViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['team', 'user', 'is_leader']
    
    def get_queryset(self):
        queryset = TeamMember.objects.select_related('team', 'user')
        
        team_id = self.request.query_params.get('team_id', None)
        if team_id:
            queryset = queryset.filter(team_id=team_id)
        
        return queryset
