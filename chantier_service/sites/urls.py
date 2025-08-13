from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SiteViewSet, SiteMemberViewSet

router = DefaultRouter()
router.register(r'sites', SiteViewSet, basename='site')
router.register(r'site-members', SiteMemberViewSet, basename='sitemember')

urlpatterns = [
    path('', include(router.urls)),
]