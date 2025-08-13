from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ResourceAllocationViewSet, TeamCompositionViewSet, TeamMemberViewSet

router = DefaultRouter()
router.register(r'resource-allocations', ResourceAllocationViewSet, basename='resourceallocation')
router.register(r'team-compositions', TeamCompositionViewSet, basename='teamcomposition')
router.register(r'team-members', TeamMemberViewSet, basename='teammember')

urlpatterns = [
    path('', include(router.urls)),
]