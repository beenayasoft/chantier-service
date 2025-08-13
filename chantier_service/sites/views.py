from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Site, SiteMember
from .serializers import SiteSerializer, SiteMemberSerializer, SiteListSerializer


class SiteViewSet(viewsets.ModelViewSet):
    queryset = Site.objects.all()
    serializer_class = SiteSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'client_id']
    search_fields = ['number', 'name', 'client_name', 'address']
    ordering_fields = ['created_at', 'start_date', 'end_date', 'number']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return SiteListSerializer
        return SiteSerializer
    
    def get_queryset(self):
        queryset = Site.objects.all()
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(number__icontains=search) |
                Q(name__icontains=search) |
                Q(client_name__icontains=search) |
                Q(address__icontains=search)
            )
        return queryset
    
    @action(detail=True, methods=['get'])
    def cockpit(self, request, pk=None):
        site = self.get_object()
        site_data = SiteSerializer(site).data
        
        cockpit_data = {
            'site': site_data,
            'kpis': {
                'budget_utilization': site.budget_utilization_percentage,
                'time_progress': site.time_progress_percentage,
                'task_completion': site.task_completion_percentage,
                'days_remaining': site.days_remaining,
            }
        }
        return Response(cockpit_data)


class SiteMemberViewSet(viewsets.ModelViewSet):
    queryset = SiteMember.objects.all()
    serializer_class = SiteMemberSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['site', 'role', 'is_active']
    
    def get_queryset(self):
        queryset = SiteMember.objects.select_related('site', 'user')
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        return queryset
