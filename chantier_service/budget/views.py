from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Sum
from .models import BudgetLine, Expense
from .serializers import (
    BudgetLineSerializer, BudgetLineListSerializer,
    ExpenseSerializer, ExpenseListSerializer
)


class BudgetLineViewSet(viewsets.ModelViewSet):
    queryset = BudgetLine.objects.all()
    serializer_class = BudgetLineSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['site', 'category']
    ordering_fields = ['category', 'total_cost_planned', 'description']
    ordering = ['category', 'description']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return BudgetLineListSerializer
        return BudgetLineSerializer
    
    def get_queryset(self):
        queryset = BudgetLine.objects.all()
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(category__icontains=search) |
                Q(description__icontains=search)
            )
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        site_id = request.query_params.get('site_id')
        if not site_id:
            return Response({'error': 'site_id required'}, status=400)
        
        budget_lines = BudgetLine.objects.filter(site_id=site_id)
        
        summary = {
            'total_planned': budget_lines.aggregate(Sum('total_cost_planned'))['total_cost_planned__sum'] or 0,
            'total_actual': sum(line.actual_cost_total for line in budget_lines),
            'categories': {}
        }
        
        for line in budget_lines:
            category = line.category or 'Non catégorisé'
            if category not in summary['categories']:
                summary['categories'][category] = {
                    'planned': 0,
                    'actual': 0,
                    'variance': 0
                }
            summary['categories'][category]['planned'] += line.total_cost_planned
            summary['categories'][category]['actual'] += line.actual_cost_total
            summary['categories'][category]['variance'] += line.cost_variance
        
        summary['total_variance'] = summary['total_actual'] - summary['total_planned']
        
        return Response(summary)


class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['budget_line', 'expense_type', 'is_manual']
    ordering_fields = ['expense_date', 'amount', 'created_at']
    ordering = ['-expense_date']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ExpenseListSerializer
        return ExpenseSerializer
    
    def get_queryset(self):
        queryset = Expense.objects.select_related('budget_line')
        
        site_id = self.request.query_params.get('site_id', None)
        if site_id:
            queryset = queryset.filter(budget_line__site_id=site_id)
        
        budget_line_id = self.request.query_params.get('budget_line_id', None)
        if budget_line_id:
            queryset = queryset.filter(budget_line_id=budget_line_id)
        
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(description__icontains=search) |
                Q(source_system__icontains=search) |
                Q(source_reference__icontains=search)
            )
        
        return queryset
    
    @action(detail=True, methods=['patch'])
    def toggle_manual(self, request, pk=None):
        expense = self.get_object()
        expense.is_manual = not expense.is_manual
        expense.save()
        return Response(ExpenseSerializer(expense).data)
