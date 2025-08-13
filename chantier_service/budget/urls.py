from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BudgetLineViewSet, ExpenseViewSet

router = DefaultRouter()
router.register(r'budget-lines', BudgetLineViewSet, basename='budgetline')
router.register(r'expenses', ExpenseViewSet, basename='expense')

urlpatterns = [
    path('', include(router.urls)),
]