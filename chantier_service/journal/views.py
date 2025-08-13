from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import SiteLogEntry, SitePhoto, SiteDocument, ActivityLog
from .serializers import (
    SiteLogEntrySerializer, SiteLogEntryListSerializer,
    SitePhotoSerializer, SiteDocumentSerializer, SiteDocumentListSerializer,
    ActivityLogSerializer, ActivityLogListSerializer
)


class SiteLogEntryViewSet(viewsets.ModelViewSet):
    queryset = SiteLogEntry.objects.all()
    serializer_class = SiteLogEntrySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['site', 'author', 'weather']
    ordering_fields = ['entry_date', 'created_at']
    ordering = ['-entry_date']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return SiteLogEntryListSerializer
        return SiteLogEntrySerializer
    
    def get_queryset(self):
        queryset = SiteLogEntry.objects.select_related('author').prefetch_related('photos')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        
        date_from = self.request.query_params.get('date_from', None)
        if date_from:
            queryset = queryset.filter(entry_date__gte=date_from)
        
        date_to = self.request.query_params.get('date_to', None)
        if date_to:
            queryset = queryset.filter(entry_date__lte=date_to)
        
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(work_performed__icontains=search) |
                Q(events_remarks__icontains=search) |
                Q(equipment_used__icontains=search)
            )
        
        return queryset


class SitePhotoViewSet(viewsets.ModelViewSet):
    queryset = SitePhoto.objects.all()
    serializer_class = SitePhotoSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['log_entry']
    ordering_fields = ['taken_at', 'created_at']
    ordering = ['-taken_at']
    
    def get_queryset(self):
        queryset = SitePhoto.objects.select_related('log_entry')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(log_entry__site_id=site_id)
        
        log_entry_id = self.request.query_params.get('log_entry_id', None)
        if log_entry_id:
            queryset = queryset.filter(log_entry_id=log_entry_id)
        
        return queryset


class SiteDocumentViewSet(viewsets.ModelViewSet):
    queryset = SiteDocument.objects.all()
    serializer_class = SiteDocumentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['site', 'document_type', 'is_public']
    ordering_fields = ['upload_date', 'title']
    ordering = ['-upload_date']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return SiteDocumentListSerializer
        return SiteDocumentSerializer
    
    def get_queryset(self):
        queryset = SiteDocument.objects.select_related('uploaded_by')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(document_type__icontains=search)
            )
        
        tags = self.request.query_params.get('tags', None)
        if tags:
            tag_list = tags.split(',')
            for tag in tag_list:
                queryset = queryset.filter(tags__contains=[tag.strip()])
        
        return queryset


class ActivityLogViewSet(viewsets.ModelViewSet):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['site', 'activity_type', 'user', 'is_important']
    ordering_fields = ['created_at']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ActivityLogListSerializer
        return ActivityLogSerializer
    
    def get_queryset(self):
        queryset = ActivityLog.objects.select_related('user')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        
        important_only = self.request.query_params.get('important_only', None)
        if important_only and important_only.lower() == 'true':
            queryset = queryset.filter(is_important=True)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def feed(self, request):
        site_id = request.query_params.get('site_id')
        if not site_id:
            return Response({'error': 'site_id required'}, status=400)
        
        activities = self.get_queryset().filter(site_id=site_id)[:20]
        
        return Response({
            'activities': ActivityLogListSerializer(activities, many=True).data,
            'count': activities.count()
        })
