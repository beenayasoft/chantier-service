from django.db import models
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from core.models import TenantAwareModel
from sites.models import Site


class PhaseStatusChoices(models.TextChoices):
    """
    Status choices for phases.
    """
    NOT_STARTED = 'not_started', 'Non Commencée'
    IN_PROGRESS = 'in_progress', 'En Cours'
    COMPLETED = 'completed', 'Terminée'
    ON_HOLD = 'on_hold', 'En Pause'
    CANCELLED = 'cancelled', 'Annulée'


class Phase(TenantAwareModel):
    """
    Model representing a phase within a construction site.
    Phases help organize work into logical groups (e.g., "Gros Œuvre", "Second Œuvre").
    """
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='phases')
    name = models.CharField(max_length=200, verbose_name="Nom de la phase")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # Status
    status = models.CharField(
        max_length=20,
        choices=PhaseStatusChoices.choices,
        default=PhaseStatusChoices.NOT_STARTED,
        verbose_name="Statut"
    )
    
    # Planning dates
    planned_start_date = models.DateField(verbose_name="Date de début prévue")
    planned_end_date = models.DateField(verbose_name="Date de fin prévue")
    actual_start_date = models.DateField(null=True, blank=True, verbose_name="Date de début réelle")
    actual_end_date = models.DateField(null=True, blank=True, verbose_name="Date de fin réelle")
    
    # Ordering
    order = models.PositiveIntegerField(default=1, verbose_name="Ordre")
    
    # Progress tracking
    progress_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        verbose_name="Avancement (%)"
    )

    class Meta:
        verbose_name = "Phase"
        verbose_name_plural = "Phases"
        ordering = ['site', 'order']
        unique_together = ['site', 'order']

    def __str__(self):
        return f"{self.site.number} - {self.name}"

    def clean(self):
        if self.planned_start_date and self.planned_end_date:
            if self.planned_start_date > self.planned_end_date:
                raise ValidationError("La date de début ne peut pas être postérieure à la date de fin.")
    
    @property
    def start_date(self):
        """Raccourci vers planned_start_date"""
        return self.planned_start_date
    
    @property
    def end_date(self):
        """Raccourci vers planned_end_date"""
        return self.planned_end_date
    
    @property
    def duration_days(self):
        """Calcule la durée en jours"""
        if self.planned_start_date and self.planned_end_date:
            return (self.planned_end_date - self.planned_start_date).days + 1
        return 0


class TaskStatusChoices(models.TextChoices):
    """
    Status choices for tasks.
    """
    NOT_STARTED = 'not_started', 'Non Commencée'
    IN_PROGRESS = 'in_progress', 'En Cours'
    COMPLETED = 'completed', 'Terminée'
    ON_HOLD = 'on_hold', 'En Pause'
    CANCELLED = 'cancelled', 'Annulée'


class TaskPriorityChoices(models.TextChoices):
    """
    Priority choices for tasks.
    """
    LOW = 'low', 'Faible'
    MEDIUM = 'medium', 'Moyenne'
    HIGH = 'high', 'Élevée'
    URGENT = 'urgent', 'Urgente'


class Task(TenantAwareModel):
    """
    Model representing a specific task within a phase.
    Tasks are the detailed work items that need to be completed.
    """
    phase = models.ForeignKey(Phase, on_delete=models.CASCADE, related_name='tasks')
    name = models.CharField(max_length=200, verbose_name="Nom de la tâche")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # Status and Priority
    status = models.CharField(
        max_length=20,
        choices=TaskStatusChoices.choices,
        default=TaskStatusChoices.NOT_STARTED,
        verbose_name="Statut"
    )
    priority = models.CharField(
        max_length=20,
        choices=TaskPriorityChoices.choices,
        default=TaskPriorityChoices.MEDIUM,
        verbose_name="Priorité"
    )
    
    # Assignment
    assigned_user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tasks',
        verbose_name="Utilisateur assigné"
    )
    
    # Planning dates
    planned_start_date = models.DateField(verbose_name="Date de début prévue")
    planned_end_date = models.DateField(verbose_name="Date de fin prévue")
    actual_start_date = models.DateField(null=True, blank=True, verbose_name="Date de début réelle")
    actual_end_date = models.DateField(null=True, blank=True, verbose_name="Date de fin réelle")
    
    # Duration and hours
    estimated_duration_days = models.PositiveIntegerField(
        null=True, 
        blank=True, 
        verbose_name="Durée estimée (jours)"
    )
    estimated_hours = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Heures estimées"
    )
    actual_hours = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Heures réelles"
    )
    
    # Progress tracking
    progress_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        verbose_name="Avancement (%)"
    )
    
    # Notes and external references
    notes = models.TextField(blank=True, verbose_name="Notes")
    subcontractor_id = models.CharField(
        max_length=50, 
        null=True, 
        blank=True, 
        verbose_name="ID Sous-traitant (tiers-service)"
    )

    class Meta:
        verbose_name = "Tâche"
        verbose_name_plural = "Tâches"
        ordering = ['phase', 'planned_start_date']

    def __str__(self):
        return f"{self.phase.site.number} - {self.phase.name} - {self.name}"

    def clean(self):
        if self.planned_start_date and self.planned_end_date:
            if self.planned_start_date > self.planned_end_date:
                raise ValidationError("La date de début ne peut pas être postérieure à la date de fin.")

    @property
    def site(self):
        """Convenience property to access the site through the phase."""
        return self.phase.site
    
    @property
    def start_date(self):
        """Raccourci vers planned_start_date"""
        return self.planned_start_date
    
    @property
    def end_date(self):
        """Raccourci vers planned_end_date"""
        return self.planned_end_date
    
    @property
    def duration_days(self):
        """Calcule la durée en jours"""
        if self.planned_start_date and self.planned_end_date:
            return (self.planned_end_date - self.planned_start_date).days + 1
        return 0
    
    @property
    def is_delayed(self):
        """Détermine si la tâche est en retard"""
        from datetime import date
        if not self.planned_end_date:
            return False
        
        today = date.today()
        if self.status == 'completed':
            return False
        
        return today > self.planned_end_date


class TaskDependency(TenantAwareModel):
    """
    Model representing dependencies between tasks.
    Implements "Finish-to-Start" relationships where a task cannot start until another finishes.
    """
    predecessor = models.ForeignKey(
        Task, 
        on_delete=models.CASCADE, 
        related_name='successor_dependencies',
        verbose_name="Tâche prédécesseur"
    )
    successor = models.ForeignKey(
        Task, 
        on_delete=models.CASCADE, 
        related_name='predecessor_dependencies',
        verbose_name="Tâche successeur"
    )
    dependency_type = models.CharField(
        max_length=20,
        default='finish_to_start',
        verbose_name="Type de dépendance"
    )
    lag_days = models.IntegerField(
        default=0,
        verbose_name="Décalage en jours"
    )

    class Meta:
        verbose_name = "Dépendance de tâche"
        verbose_name_plural = "Dépendances de tâches"
        unique_together = ['predecessor', 'successor']

    def __str__(self):
        return f"{self.predecessor.name} → {self.successor.name}"

    def clean(self):
        # Prevent self-dependency
        if self.predecessor == self.successor:
            raise ValidationError("Une tâche ne peut pas dépendre d'elle-même.")
        
        # Prevent circular dependencies (basic check)
        if TaskDependency.objects.filter(
            predecessor=self.successor, 
            successor=self.predecessor
        ).exists():
            raise ValidationError("Dépendance circulaire détectée.")
