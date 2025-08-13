from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PhaseViewSet, TaskViewSet, TaskDependencyViewSet

router = DefaultRouter()
router.register(r'phases', PhaseViewSet, basename='phase')
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'task-dependencies', TaskDependencyViewSet, basename='taskdependency')

urlpatterns = [
    path('', include(router.urls)),
]