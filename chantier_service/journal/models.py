from django.db import models
from django.contrib.auth.models import User
from core.models import TenantAwareModel
from sites.models import Site


class WeatherChoices(models.TextChoices):
    """
    Weather condition choices for site journal entries.
    """
    SUNNY = 'sunny', 'Ensoleillé'
    CLOUDY = 'cloudy', 'Nuageux'
    RAINY = 'rainy', 'Pluvieux'
    STORMY = 'stormy', 'Orageux'
    SNOWY = 'snowy', 'Neigeux'
    WINDY = 'windy', 'Venteux'
    FOG = 'fog', 'Brouillard'


class SiteLogEntry(TenantAwareModel):
    """
    Model representing a daily journal entry for a construction site.
    Captures daily activities, weather, personnel, and important events.
    """
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='log_entries')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Auteur")
    
    # Entry date and time
    entry_date = models.DateField(verbose_name="Date")
    
    # Weather conditions
    weather = models.CharField(
        max_length=20,
        choices=WeatherChoices.choices,
        verbose_name="Conditions météorologiques"
    )
    temperature_min = models.IntegerField(null=True, blank=True, verbose_name="Température min (°C)")
    temperature_max = models.IntegerField(null=True, blank=True, verbose_name="Température max (°C)")
    
    # Personnel count
    internal_staff_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Effectif interne présent"
    )
    subcontractor_staff_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Effectif sous-traitants présent"
    )
    
    # Work description
    work_performed = models.TextField(verbose_name="Travaux réalisés")
    
    # Events and remarks
    events_remarks = models.TextField(
        blank=True,
        verbose_name="Événements / Remarques / Incidents"
    )
    
    # Equipment used
    equipment_used = models.TextField(
        blank=True,
        verbose_name="Matériel principal utilisé"
    )
    
    # Visitor information
    visitors = models.TextField(
        blank=True,
        verbose_name="Visiteurs (clients, architectes, etc.)"
    )

    class Meta:
        verbose_name = "Entrée de journal"
        verbose_name_plural = "Entrées de journal"
        ordering = ['-entry_date', '-created_at']
        unique_together = ['site', 'entry_date', 'author']

    def __str__(self):
        return f"{self.site.number} - {self.entry_date} - {self.author.get_full_name()}"


class SitePhoto(TenantAwareModel):
    """
    Model representing photos attached to site journal entries.
    Photos document progress, issues, or specific aspects of the construction.
    """
    log_entry = models.ForeignKey(
        SiteLogEntry,
        on_delete=models.CASCADE,
        related_name='photos',
        verbose_name="Entrée de journal"
    )
    
    # Photo metadata
    title = models.CharField(max_length=200, blank=True, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # File reference (stored in GED service)
    document_id = models.CharField(
        max_length=100,
        verbose_name="ID Document (ged-service)"
    )
    filename = models.CharField(max_length=255, verbose_name="Nom du fichier")
    
    # Photo metadata
    taken_at = models.DateTimeField(auto_now_add=True, verbose_name="Prise le")
    
    # GPS coordinates if available
    latitude = models.DecimalField(
        max_digits=10,
        decimal_places=8,
        null=True,
        blank=True,
        verbose_name="Latitude"
    )
    longitude = models.DecimalField(
        max_digits=11,
        decimal_places=8,
        null=True,
        blank=True,
        verbose_name="Longitude"
    )

    class Meta:
        verbose_name = "Photo de chantier"
        verbose_name_plural = "Photos de chantier"
        ordering = ['-taken_at']

    def __str__(self):
        title = self.title or self.filename
        return f"{self.log_entry.site.number} - {self.log_entry.entry_date} - {title}"

    @property
    def site(self):
        """Convenience property to access the site through the log entry."""
        return self.log_entry.site


class SiteDocument(TenantAwareModel):
    """
    Model representing documents linked to a construction site.
    These can be contracts, plans, reports, certificates, etc.
    """
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='documents')
    
    # Document information
    title = models.CharField(max_length=200, verbose_name="Titre")
    description = models.TextField(blank=True, verbose_name="Description")
    document_type = models.CharField(max_length=100, verbose_name="Type de document")
    
    # File reference (stored in GED service)
    document_id = models.CharField(
        max_length=100,
        verbose_name="ID Document (ged-service)"
    )
    filename = models.CharField(max_length=255, verbose_name="Nom du fichier")
    file_size = models.PositiveIntegerField(null=True, blank=True, verbose_name="Taille (bytes)")
    
    # Document metadata
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Téléchargé par")
    upload_date = models.DateTimeField(auto_now_add=True, verbose_name="Date de téléchargement")
    
    # Document categorization
    is_public = models.BooleanField(default=False, verbose_name="Public (accessible au client)")
    tags = models.JSONField(default=list, blank=True, verbose_name="Tags")

    class Meta:
        verbose_name = "Document de chantier"
        verbose_name_plural = "Documents de chantier"
        ordering = ['-upload_date']

    def __str__(self):
        return f"{self.site.number} - {self.title}"


class ActivityLog(TenantAwareModel):
    """
    Model to track all important activities and changes on a site.
    Provides an audit trail and activity feed for coordination.
    """
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='activity_logs')
    
    # Activity information
    activity_type = models.CharField(max_length=50, verbose_name="Type d'activité")
    title = models.CharField(max_length=200, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    
    # User who performed the activity
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Utilisateur")
    
    # Related objects (for linking to specific entities)
    related_object_type = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Type d'objet lié"
    )
    related_object_id = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="ID objet lié"
    )
    
    # Activity metadata
    is_important = models.BooleanField(default=False, verbose_name="Important")

    class Meta:
        verbose_name = "Journal d'activité"
        verbose_name_plural = "Journaux d'activité"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.site.number} - {self.title}"
