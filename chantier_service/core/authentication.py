import logging
from django.contrib.auth.models import AnonymousUser
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

logger = logging.getLogger(__name__)


class GatewayUser:
    """
    Classe pour représenter un utilisateur authentifié par le gateway.
    """
    def __init__(self, user_id, role, tenant_id):
        self.id = user_id
        self.user_id = user_id
        self.role = role
        self.tenant_id = tenant_id
        self.is_authenticated = True
        self.is_active = True
        self.is_anonymous = False
        
    def __str__(self):
        return f"GatewayUser(id={self.user_id}, role={self.role})"
    
    @property
    def is_staff(self):
        # Définir qui peut accéder à l'admin selon le rôle
        return self.role in ['admin', 'manager']
    
    @property
    def is_superuser(self):
        return self.role == 'admin'


class GatewayAuthentication(BaseAuthentication):
    """
    Authentification basée sur les headers du gateway.
    
    Le gateway fournit:
    - X-Tenant-ID: UUID du tenant  
    - X-User-Role: Role de l'utilisateur
    - X-User-ID: ID de l'utilisateur
    """
    
    def authenticate(self, request):
        """
        Authentifie l'utilisateur basé sur les headers du gateway.
        """
        # Vérifier que le middleware a traité la requête
        if not hasattr(request, 'tenant'):
            logger.warning("GatewayAuthMiddleware n'a pas été exécuté")
            return None
            
        # Récupérer les informations utilisateur depuis le middleware
        user_id = getattr(request, 'gateway_user_id', None)
        user_role = getattr(request, 'gateway_user_role', None)
        tenant_uuid = str(request.tenant.tenant_uuid)
        
        # Si pas d'informations utilisateur, utilisateur anonyme
        if not user_id or not user_role:
            logger.info("Requête sans authentification utilisateur")
            return None
            
        # Créer un utilisateur gateway
        gateway_user = GatewayUser(
            user_id=user_id,
            role=user_role,
            tenant_id=tenant_uuid
        )
        
        logger.info(f"Utilisateur authentifié: {gateway_user}")
        
        # Retourner (user, auth) - auth peut être None
        return (gateway_user, None)

    def authenticate_header(self, request):
        """
        Header à retourner en cas d'échec d'authentification.
        """
        return 'Gateway'


class GatewayPermission:
    """
    Classe utilitaire pour vérifier les permissions basées sur les rôles.
    """
    
    # Définition des rôles et leurs permissions
    ROLE_PERMISSIONS = {
        'admin': ['*'],  # Toutes les permissions
        'manager': ['view', 'create', 'edit', 'manage_team'],
        'project_manager': ['view', 'create', 'edit', 'manage_sites'],
        'supervisor': ['view', 'edit_own', 'journal'],
        'worker': ['view', 'journal_entry'],
        'readonly': ['view']
    }
    
    @classmethod
    def has_permission(cls, user, permission):
        """
        Vérifie si l'utilisateur a une permission donnée.
        """
        if not hasattr(user, 'role'):
            return False
            
        user_permissions = cls.ROLE_PERMISSIONS.get(user.role, [])
        
        # Admin a toutes les permissions
        if '*' in user_permissions:
            return True
            
        # Vérifier permission spécifique
        return permission in user_permissions
    
    @classmethod
    def can_access_site(cls, user, site):
        """
        Vérifie si l'utilisateur peut accéder à un site donné.
        """
        # Logique métier spécifique pour l'accès aux sites
        if cls.has_permission(user, '*'):
            return True
            
        # Ici on pourrait ajouter des vérifications spécifiques
        # comme vérifier si l'utilisateur est membre du site
        return cls.has_permission(user, 'view')


def require_role(*allowed_roles):
    """
    Décorateur pour vérifier les rôles autorisés.
    """
    def decorator(view_func):
        def wrapped_view(request, *args, **kwargs):
            if not hasattr(request, 'user') or not hasattr(request.user, 'role'):
                raise AuthenticationFailed("Authentification requise")
                
            if request.user.role not in allowed_roles:
                raise AuthenticationFailed(f"Rôle requis: {', '.join(allowed_roles)}")
                
            return view_func(request, *args, **kwargs)
        return wrapped_view
    return decorator