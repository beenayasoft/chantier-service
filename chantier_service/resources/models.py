from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from core.models import TenantAwareModel
from sites.models import Site
from planning.models import Task


class ResourceTypeChoices(models.TextChoices):
    """
    Types of resources that can be allocated.
    """
    PERSONNEL = 'personnel', 'Personnel'
    EQUIPMENT = 'equipment', 'Matériel'
    SUBCONTRACTOR = 'subcontractor', 'Sous-traitant'


class ResourceAllocation(TenantAwareModel):
    """
    Model representing the allocation of resources (personnel, equipment, subcontractors)
    to construction sites and specific tasks.
    """
    # Core allocation information
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='resource_allocations')
    task = models.ForeignKey(
        Task, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        related_name='resource_allocations',
        verbose_name="Tâche (optionnel)"
    )
    
    # Resource type and identification
    resource_type = models.CharField(
        max_length=20,
        choices=ResourceTypeChoices.choices,
        verbose_name="Type de ressource"
    )
    
    # Personnel allocation (when resource_type is PERSONNEL)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="Utilisateur"
    )
    
    # Equipment allocation (when resource_type is EQUIPMENT)
    equipment_id = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="ID Matériel (material-service)"
    )
    equipment_name = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        verbose_name="Nom du matériel"
    )
    
    # Subcontractor allocation (when resource_type is SUBCONTRACTOR)
    subcontractor_id = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="ID Sous-traitant (tiers-service)"
    )
    subcontractor_name = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        verbose_name="Nom du sous-traitant"
    )
    
    # Allocation period
    start_date = models.DateField(verbose_name="Date de début")
    end_date = models.DateField(verbose_name="Date de fin")
    
    # Status
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    
    # Additional information
    notes = models.TextField(blank=True, verbose_name="Remarques")

    class Meta:
        verbose_name = "Affectation de ressource"
        verbose_name_plural = "Affectations de ressources"
        ordering = ['site', 'start_date']

    def __str__(self):
        resource_name = self.get_resource_name()
        task_info = f" - {self.task.name}" if self.task else ""
        return f"{self.site.number} - {resource_name}{task_info}"

    def get_resource_name(self):
        """Return the name of the allocated resource based on type."""
        if self.resource_type == ResourceTypeChoices.PERSONNEL and self.user:
            return self.user.get_full_name() or self.user.username
        elif self.resource_type == ResourceTypeChoices.EQUIPMENT:
            return self.equipment_name or f"Équipement #{self.equipment_id}"
        elif self.resource_type == ResourceTypeChoices.SUBCONTRACTOR:
            return self.subcontractor_name or f"Sous-traitant #{self.subcontractor_id}"
        return "Ressource inconnue"

    def clean(self):
        # Validate that the appropriate fields are filled based on resource type
        if self.resource_type == ResourceTypeChoices.PERSONNEL:
            if not self.user:
                raise ValidationError("Un utilisateur doit être sélectionné pour une affectation de personnel.")
        elif self.resource_type == ResourceTypeChoices.EQUIPMENT:
            if not self.equipment_id:
                raise ValidationError("Un ID matériel doit être fourni pour une affectation d'équipement.")
        elif self.resource_type == ResourceTypeChoices.SUBCONTRACTOR:
            if not self.subcontractor_id:
                raise ValidationError("Un ID sous-traitant doit être fourni pour une affectation de sous-traitant.")
        
        # Validate dates
        if self.start_date and self.end_date:
            if self.start_date > self.end_date:
                raise ValidationError("La date de début ne peut pas être postérieure à la date de fin.")
        
        # Validate that task belongs to the same site if specified
        if self.task and self.task.phase.site != self.site:
            raise ValidationError("La tâche doit appartenir au même chantier.")


class TeamComposition(TenantAwareModel):
    """
    Model to define predefined team compositions that can be quickly assigned to sites.
    Helps streamline resource allocation for similar types of work.
    """
    name = models.CharField(max_length=200, verbose_name="Nom de l'équipe")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # Team members
    members = models.ManyToManyField(
        User,
        through='TeamMember',
        verbose_name="Membres de l'équipe"
    )
    
    # Standard equipment for this team
    standard_equipment_ids = models.JSONField(
        default=list,
        blank=True,
        verbose_name="IDs matériel standard"
    )
    
    is_active = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Composition d'équipe"
        verbose_name_plural = "Compositions d'équipes"
        ordering = ['name']

    def __str__(self):
        return self.name


class TeamMember(TenantAwareModel):
    """
    Through model for the many-to-many relationship between TeamComposition and User.
    Allows storing additional information about each team member's role.
    """
    team = models.ForeignKey(TeamComposition, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=100, verbose_name="Rôle dans l'équipe")
    is_leader = models.BooleanField(default=False, verbose_name="Chef d'équipe")

    class Meta:
        verbose_name = "Membre d'équipe type"
        verbose_name_plural = "Membres d'équipe types"
        unique_together = ['team', 'user']

    def __str__(self):
        leader_info = " (Chef)" if self.is_leader else ""
        return f"{self.team.name} - {self.user.get_full_name()} ({self.role}){leader_info}"
