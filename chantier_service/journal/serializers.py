from rest_framework import serializers
from .models import SiteLogEntry, SitePhoto, SiteDocument, ActivityLog


class SitePhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SitePhoto
        fields = [
            'id', 'log_entry', 'title', 'description', 'document_id',
            'filename', 'taken_at', 'latitude', 'longitude',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'taken_at', 'created_at', 'updated_at')


class SiteLogEntrySerializer(serializers.ModelSerializer):
    photos = SitePhotoSerializer(many=True, read_only=True)
    author_name = serializers.SerializerMethodField()
    
    class Meta:
        model = SiteLogEntry
        fields = [
            'id', 'site', 'author', 'author_name', 'entry_date', 'weather',
            'temperature_min', 'temperature_max', 'internal_staff_count',
            'subcontractor_staff_count', 'work_performed', 'events_remarks',
            'equipment_used', 'visitors', 'photos', 'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def get_author_name(self, obj):
        return obj.author.get_full_name() or obj.author.username


class SiteDocumentSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.SerializerMethodField()
    
    class Meta:
        model = SiteDocument
        fields = [
            'id', 'site', 'title', 'description', 'document_type',
            'document_id', 'filename', 'file_size', 'uploaded_by',
            'uploaded_by_name', 'upload_date', 'is_public', 'tags',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'upload_date', 'created_at', 'updated_at')
    
    def get_uploaded_by_name(self, obj):
        if obj.uploaded_by:
            return obj.uploaded_by.get_full_name() or obj.uploaded_by.username
        return None


class ActivityLogSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()
    
    class Meta:
        model = ActivityLog
        fields = [
            'id', 'site', 'activity_type', 'title', 'description',
            'user', 'user_name', 'related_object_type', 'related_object_id',
            'is_important', 'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def get_user_name(self, obj):
        if obj.user:
            return obj.user.get_full_name() or obj.user.username
        return None


class SiteLogEntryListSerializer(serializers.ModelSerializer):
    author_name = serializers.SerializerMethodField()
    photos_count = serializers.SerializerMethodField()
    
    class Meta:
        model = SiteLogEntry
        fields = [
            'id', 'site', 'author', 'author_name', 'entry_date',
            'weather', 'internal_staff_count', 'subcontractor_staff_count',
            'photos_count', 'created_at'
        ]
    
    def get_author_name(self, obj):
        return obj.author.get_full_name() or obj.author.username
    
    def get_photos_count(self, obj):
        return obj.photos.count()


class SiteDocumentListSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.SerializerMethodField()
    
    class Meta:
        model = SiteDocument
        fields = [
            'id', 'site', 'title', 'document_type', 'filename',
            'file_size', 'uploaded_by_name', 'upload_date', 'is_public'
        ]
    
    def get_uploaded_by_name(self, obj):
        if obj.uploaded_by:
            return obj.uploaded_by.get_full_name() or obj.uploaded_by.username
        return None


class ActivityLogListSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()
    
    class Meta:
        model = ActivityLog
        fields = [
            'id', 'site', 'activity_type', 'title', 'user_name',
            'is_important', 'created_at'
        ]
    
    def get_user_name(self, obj):
        if obj.user:
            return obj.user.get_full_name() or obj.user.username
        return None