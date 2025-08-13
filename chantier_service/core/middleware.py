import uuid
import logging
from django.http import JsonResponse
from django.db import connection
from django_tenants.utils import schema_context
from django_tenants.management.commands.migrate_schemas import Command as MigrateCommand
from .models import Client, Domain

logger = logging.getLogger(__name__)


class GatewayAuthMiddleware:
    """
    Middleware pour gérer l'authentification via le gateway.
    
    Le gateway envoie dans les headers:
    - X-Tenant-ID: UUID du tenant
    - X-User-Role: Role de l'utilisateur
    - X-User-ID: ID de l'utilisateur (optionnel)
    
    Ce middleware:
    1. Extrait les informations du gateway
    2. Vérifie si le tenant existe, sinon le crée automatiquement
    3. Sélectionne le bon schéma tenant
    4. Effectue les migrations si nécessaire
    """
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Extraire les informations du gateway des headers
        tenant_id = request.META.get('HTTP_X_TENANT_ID')
        user_role = request.META.get('HTTP_X_USER_ROLE')
        user_id = request.META.get('HTTP_X_USER_ID')
        
        # Si pas de tenant_id, utiliser le tenant par défaut ou retourner erreur
        if not tenant_id:
            return JsonResponse({
                'error': 'X-Tenant-ID header manquant'
            }, status=400)
        
        try:
            # Valider que c'est un UUID valide
            tenant_uuid = uuid.UUID(tenant_id)
        except ValueError:
            return JsonResponse({
                'error': 'X-Tenant-ID doit être un UUID valide'
            }, status=400)
        
        try:
            # Chercher le tenant par UUID
            tenant = self._get_or_create_tenant(tenant_uuid)
            
            # Attacher les informations du gateway à la request
            request.tenant = tenant
            request.gateway_user_role = user_role
            request.gateway_user_id = user_id
            
            # Sélectionner le schéma du tenant
            connection.set_tenant(tenant)
            
            logger.info(f"Tenant sélectionné: {tenant.name} (UUID: {tenant_uuid})")
            
        except Exception as e:
            logger.error(f"Erreur lors de la sélection du tenant {tenant_uuid}: {str(e)}")
            return JsonResponse({
                'error': f'Erreur tenant: {str(e)}'
            }, status=500)

        response = self.get_response(request)
        return response

    def _get_or_create_tenant(self, tenant_uuid):
        """
        Récupère un tenant par son UUID, ou le crée s'il n'existe pas.
        """
        try:
            # Essayer de trouver le tenant existant
            tenant = Client.objects.get(tenant_uuid=tenant_uuid)
            logger.info(f"Tenant trouvé: {tenant.name}")
            return tenant
            
        except Client.DoesNotExist:
            # Le tenant n'existe pas, le créer automatiquement
            logger.info(f"Création automatique du tenant {tenant_uuid}")
            return self._create_new_tenant(tenant_uuid)

    def _create_new_tenant(self, tenant_uuid):
        """
        Crée un nouveau tenant avec son schéma et effectue les migrations.
        """
        # Générer un nom de schéma unique basé sur l'UUID
        schema_name = f"tenant_{str(tenant_uuid).replace('-', '_')[:20]}"
        
        # Créer le tenant
        tenant = Client.objects.create(
            tenant_uuid=tenant_uuid,
            schema_name=schema_name,
            name=f"Tenant {tenant_uuid}",
            description=f"Tenant créé automatiquement par le gateway",
            is_active=True
        )
        
        # Créer un domaine par défaut pour le tenant
        Domain.objects.create(
            domain=f"{schema_name}.beenaya.app",
            tenant=tenant,
            is_primary=True
        )
        
        # Exécuter les migrations pour le nouveau schéma
        self._migrate_tenant_schema(tenant)
        
        logger.info(f"Nouveau tenant créé: {tenant.name} (schéma: {schema_name})")
        return tenant

    def _migrate_tenant_schema(self, tenant):
        """
        Exécute les migrations pour le schéma du tenant.
        """
        try:
            with schema_context(tenant.schema_name):
                # Utiliser la commande de migration de django-tenants
                migrate_command = MigrateCommand()
                migrate_command.execute_from_command_line([
                    'migrate_schemas', 
                    '--tenant'
                ])
                logger.info(f"Migrations exécutées pour le tenant {tenant.name}")
                
        except Exception as e:
            logger.error(f"Erreur lors des migrations pour {tenant.name}: {str(e)}")
            # Ne pas faire échouer la création du tenant pour une erreur de migration
            pass


class GatewayUserMiddleware:
    """
    Middleware pour gérer l'utilisateur depuis le gateway.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Ce middleware s'exécute après GatewayAuthMiddleware
        if hasattr(request, 'gateway_user_id') and request.gateway_user_id:
            # Ici on pourrait créer/récupérer l'utilisateur depuis le service d'authentification
            # Pour l'instant, on stocke juste les infos dans la request
            request.user_id = request.gateway_user_id
            request.user_role = request.gateway_user_role
        
        response = self.get_response(request)
        return response