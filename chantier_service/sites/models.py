from django.db import models
from django.contrib.auth.models import User
from core.models import TenantAwareModel, StatusChoices


class SiteStatusChoices(models.TextChoices):
    """
    Status choices specific to construction sites.
    """
    PLANNING = 'planning', 'Planification'
    IN_PROGRESS = 'in_progress', 'En Cours'
    ON_HOLD = 'on_hold', 'En Pause'
    COMPLETED = 'completed', 'Terminé'
    CANCELLED = 'cancelled', 'Annulé'


class Site(TenantAwareModel):
    """
    Main model representing a construction site (chantier).
    Central entity that links all other modules.
    """
    # Basic information
    name = models.CharField(max_length=200, verbose_name="Nom du chantier")
    number = models.CharField(max_length=50, unique=True, verbose_name="Numéro de chantier")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # Status and dates
    status = models.CharField(
        max_length=20,
        choices=SiteStatusChoices.choices,
        default=SiteStatusChoices.PLANNING,
        verbose_name="Statut"
    )
    planned_start_date = models.DateField(verbose_name="Date de début prévue")
    planned_end_date = models.DateField(verbose_name="Date de fin prévue")
    actual_start_date = models.DateField(null=True, blank=True, verbose_name="Date de début réelle")
    actual_end_date = models.DateField(null=True, blank=True, verbose_name="Date de fin réelle")
    
    # Location
    address = models.TextField(verbose_name="Adresse du chantier")
    
    # External references (integration with other services)
    client_id = models.CharField(max_length=50, verbose_name="ID Client (tiers-service)")
    source_opportunity_id = models.CharField(
        max_length=50, 
        null=True, 
        blank=True, 
        verbose_name="ID Opportunité source"
    )
    
    # Team assignments
    project_manager = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_sites',
        verbose_name="Conducteur de travaux"
    )
    site_supervisor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='supervised_sites',
        verbose_name="Chef de chantier"
    )
    
    # Progress tracking
    overall_progress = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        verbose_name="Avancement global (%)"
    )

    class Meta:
        verbose_name = "Chantier"
        verbose_name_plural = "Chantiers"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.number} - {self.name}"
    
    @property
    def budget_utilization_percentage(self):
        """Calcule le pourcentage d'utilisation du budget"""
        # TODO: Intégrer avec le module budget
        return 0.0
    
    @property
    def time_progress_percentage(self):
        """Calcule le pourcentage de progression temporelle"""
        from datetime import date
        if not self.planned_start_date or not self.planned_end_date:
            return 0.0
        
        today = date.today()
        if today < self.planned_start_date:
            return 0.0
        elif today > self.planned_end_date:
            return 100.0
        
        total_days = (self.planned_end_date - self.planned_start_date).days
        elapsed_days = (today - self.planned_start_date).days
        return round((elapsed_days / total_days) * 100, 2) if total_days > 0 else 0.0
    
    @property
    def task_completion_percentage(self):
        """Calcule le pourcentage de tâches complétées"""
        # TODO: Intégrer avec le module planning
        return self.overall_progress
    
    @property
    def days_remaining(self):
        """Calcule le nombre de jours restants"""
        from datetime import date
        if not self.planned_end_date:
            return None
        
        today = date.today()
        if today > self.planned_end_date:
            return 0
        
        return (self.planned_end_date - today).days


class SiteMember(TenantAwareModel):
    """
    Model to track team members assigned to a site.
    Allows multiple users to be associated with a site with different roles.
    """
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=100, verbose_name="Rôle")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    start_date = models.DateField(verbose_name="Date de début")
    end_date = models.DateField(null=True, blank=True, verbose_name="Date de fin")

    class Meta:
        verbose_name = "Membre d'équipe"
        verbose_name_plural = "Membres d'équipe"
        unique_together = ['site', 'user', 'role']

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.role} ({self.site.name})"
