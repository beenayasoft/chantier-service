import uuid
from django.db import models
from django.contrib.auth.models import User
from django_tenants.models import TenantMixin, DomainMixin


class Client(TenantMixin):
    """
    Tenant model representing a client company (organization).
    This model will be stored in the public schema and defines each tenant.
    """
    # Gateway integration - UUID pour l'identification par le gateway
    tenant_uuid = models.UUIDField(null=True, blank=True, verbose_name="Tenant UUID")
    
    name = models.CharField(max_length=200, verbose_name="Nom de l'entreprise")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # Company information
    company_type = models.CharField(max_length=100, blank=True, verbose_name="Type d'entreprise")
    siret = models.CharField(max_length=14, blank=True, verbose_name="SIRET")
    address = models.TextField(blank=True, verbose_name="Adresse")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Téléphone")
    email = models.EmailField(blank=True, verbose_name="Email")
    
    # Subscription information
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Default true, schema will be automatically created and synced when saved
    auto_create_schema = True

    class Meta:
        verbose_name = "Client (Tenant)"
        verbose_name_plural = "Clients (Tenants)"

    def __str__(self):
        return self.name


class Domain(DomainMixin):
    """
    Domain model for django-tenants.
    Links domain names to tenants for routing.
    """
    pass


class TimeStampedModel(models.Model):
    """
    Base abstract model that provides self-updating 'created_at' and 'updated_at' fields.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class TenantAwareModel(TimeStampedModel):
    """
    Base abstract model for multi-tenant architecture.
    All models inheriting from this will be automatically isolated by tenant schema.
    With django-tenants, no organization_id field is needed as isolation is done at the database schema level.
    """
    class Meta:
        abstract = True


class StatusChoices(models.TextChoices):
    """
    Common status choices used across multiple models.
    """
    ACTIVE = 'active', 'Active'
    INACTIVE = 'inactive', 'Inactive'
    ARCHIVED = 'archived', 'Archived'
