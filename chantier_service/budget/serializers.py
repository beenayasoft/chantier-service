from rest_framework import serializers
from .models import BudgetLine, Expense


class BudgetLineSerializer(serializers.ModelSerializer):
    actual_cost_total = serializers.ReadOnlyField()
    cost_variance = serializers.ReadOnlyField()
    cost_variance_percentage = serializers.ReadOnlyField()
    billable_amount_current = serializers.ReadOnlyField()
    
    class Meta:
        model = BudgetLine
        fields = [
            'id', 'site', 'description', 'category', 'estimated_quantity', 'unit',
            'unit_cost_planned', 'total_cost_planned', 'unit_selling_price', 
            'total_selling_price', 'progress_percentage', 'actual_cost_total',
            'cost_variance', 'cost_variance_percentage', 'billable_amount_current',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at')


class ExpenseSerializer(serializers.ModelSerializer):
    budget_line_description = serializers.CharField(source='budget_line.description', read_only=True)
    site = serializers.ReadOnlyField(source='budget_line.site.id')
    
    class Meta:
        model = Expense
        fields = [
            'id', 'budget_line', 'budget_line_description', 'site',
            'expense_type', 'amount', 'description', 'expense_date',
            'source_system', 'source_reference', 'is_manual',
            'created_at', 'updated_at'
        ]
        read_only_fields = ('id', 'created_at', 'updated_at', 'site')


class BudgetLineListSerializer(serializers.ModelSerializer):
    actual_cost_total = serializers.ReadOnlyField()
    cost_variance = serializers.ReadOnlyField()
    cost_variance_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = BudgetLine
        fields = [
            'id', 'description', 'category', 'total_cost_planned',
            'actual_cost_total', 'cost_variance', 'cost_variance_percentage',
            'progress_percentage'
        ]


class ExpenseListSerializer(serializers.ModelSerializer):
    budget_line_description = serializers.CharField(source='budget_line.description', read_only=True)
    
    class Meta:
        model = Expense
        fields = [
            'id', 'budget_line', 'budget_line_description', 'description',
            'amount', 'expense_date', 'expense_type', 'is_manual'
        ]