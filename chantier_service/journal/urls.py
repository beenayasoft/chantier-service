from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SiteLogEntryViewSet, SitePhotoViewSet, SiteDocumentViewSet, ActivityLogViewSet

router = DefaultRouter()
router.register(r'journal-entries', SiteLogEntryViewSet, basename='sitelogentry')
router.register(r'photos', SitePhotoViewSet, basename='sitephoto')
router.register(r'documents', SiteDocumentViewSet, basename='sitedocument')
router.register(r'activity-logs', ActivityLogViewSet, basename='activitylog')

urlpatterns = [
    path('', include(router.urls)),
]