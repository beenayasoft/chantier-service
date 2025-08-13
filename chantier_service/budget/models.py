from django.db import models
from decimal import Decimal
from core.models import TenantAwareModel
from sites.models import Site


class BudgetLine(TenantAwareModel):
    """
    Model representing a budget line item for a construction site.
    These are typically imported from quotes/opportunities and track planned vs actual costs.
    """
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='budget_lines')
    
    # Description and categorization
    description = models.CharField(max_length=500, verbose_name="Description de la prestation")
    category = models.CharField(max_length=100, blank=True, verbose_name="Catégorie")
    
    # Quantities
    estimated_quantity = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        null=True, 
        blank=True,
        verbose_name="Quantité estimée"
    )
    unit = models.CharField(max_length=50, blank=True, verbose_name="Unité")
    
    # Planned costs (from quote/opportunity)
    unit_cost_planned = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name="Déboursé sec unitaire prévu"
    )
    total_cost_planned = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        verbose_name="Déboursé sec total prévu"
    )
    
    # Planned selling price
    unit_selling_price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name="Prix de vente unitaire"
    )
    total_selling_price = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        verbose_name="Prix de vente total"
    )
    
    # Progress tracking
    progress_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        verbose_name="Avancement (%)"
    )

    class Meta:
        verbose_name = "Ligne budgétaire"
        verbose_name_plural = "Lignes budgétaires"
        ordering = ['site', 'category', 'description']

    def __str__(self):
        return f"{self.site.number} - {self.description}"

    @property
    def actual_cost_total(self):
        """Calculate total actual cost from all related expenses."""
        return self.expenses.aggregate(
            total=models.Sum('amount')
        )['total'] or Decimal('0.00')

    @property
    def cost_variance(self):
        """Calculate variance between planned and actual costs."""
        return self.actual_cost_total - self.total_cost_planned

    @property
    def cost_variance_percentage(self):
        """Calculate cost variance as percentage."""
        if self.total_cost_planned > 0:
            return float((self.cost_variance / self.total_cost_planned) * 100)
        return 0.0

    @property
    def billable_amount_current(self):
        """Calculate current billable amount based on progress."""
        return (Decimal(str(self.progress_percentage)) / 100) * self.total_selling_price


class ExpenseTypeChoices(models.TextChoices):
    """
    Types of expenses that can be tracked.
    """
    LABOR = 'labor', 'Main d\'œuvre'
    SUPPLY = 'supply', 'Fourniture'
    SUBCONTRACT = 'subcontract', 'Sous-traitance'
    EQUIPMENT = 'equipment', 'Matériel'
    OTHER = 'other', 'Autre'


class Expense(TenantAwareModel):
    """
    Model representing an actual expense charged to a budget line.
    Can be created manually or automatically from other services.
    """
    budget_line = models.ForeignKey(BudgetLine, on_delete=models.CASCADE, related_name='expenses')
    
    # Expense details
    expense_type = models.CharField(
        max_length=20,
        choices=ExpenseTypeChoices.choices,
        verbose_name="Type de dépense"
    )
    amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name="Montant"
    )
    description = models.CharField(max_length=500, verbose_name="Description")
    expense_date = models.DateField(verbose_name="Date de la dépense")
    
    # Source tracking
    source_system = models.CharField(
        max_length=50, 
        blank=True,
        verbose_name="Système source"
    )
    source_reference = models.CharField(
        max_length=100, 
        blank=True,
        verbose_name="Référence source"
    )
    
    # Manual vs automatic tracking
    is_manual = models.BooleanField(default=True, verbose_name="Saisie manuelle")

    class Meta:
        verbose_name = "Dépense"
        verbose_name_plural = "Dépenses"
        ordering = ['-expense_date', '-created_at']

    def __str__(self):
        return f"{self.expense_date} - {self.description} ({self.amount}€)"

    @property
    def site(self):
        """Convenience property to access the site through the budget line."""
        return self.budget_line.site
