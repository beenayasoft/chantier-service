from typing import Dict, Any, Optional
from django.conf import settings
from .base import BaseServiceClient, MockServiceMixin


class AuthServiceClient(MockServiceMixin, BaseServiceClient):
    """
    Client for the authentification-service API.
    Handles user authentication and user details.
    """
    
    def __init__(self):
        base_url = getattr(settings, 'AUTH_SERVICE_URL', 'http://localhost:8001')
        super().__init__(base_url, 'auth')
    
    def get_user_details(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user details by ID."""
        return self.get(f'/users/{user_id}')
    
    def validate_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Validate an authentication token and return user info."""
        return self.post('/auth/validate', json={'token': token})
    
    def get_users_by_role(self, role: str, tenant_id: str = None) -> list[Dict[str, Any]]:
        """Get users by role, optionally filtered by tenant."""
        params = {'role': role}
        if tenant_id:
            params['tenant_id'] = tenant_id
        response = self.get('/users', params=params)
        return response.get('users', []) if response else []
    
    def get_user_permissions(self, user_id: str, tenant_id: str) -> list[str]:
        """Get user permissions for a specific tenant."""
        response = self.get(f'/users/{user_id}/permissions', params={'tenant_id': tenant_id})
        return response.get('permissions', []) if response else []
    
    def get_mock_data(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Return mock data for development."""
        if 'users/' in endpoint and method == 'GET':
            if '/permissions' in endpoint:
                return {
                    'permissions': [
                        'site.view',
                        'site.create',
                        'site.update',
                        'planning.view',
                        'planning.update',
                        'budget.view',
                        'resources.view',
                        'journal.create'
                    ]
                }
            else:
                # Single user details
                user_id = endpoint.split('/')[-1]
                return {
                    'id': user_id,
                    'username': 'jdupont',
                    'email': 'j.dupont@entreprise.fr',
                    'first_name': 'Jean',
                    'last_name': 'Dupont',
                    'role': 'conducteur_travaux',
                    'phone': '06.12.34.56.78',
                    'is_active': True,
                    'tenant_id': 'tenant_123'
                }
        
        elif endpoint == '/users' and method == 'GET':
            # Users by role
            return {
                'users': [
                    {
                        'id': 'user_1',
                        'username': 'jdupont',
                        'email': 'j.dupont@entreprise.fr',
                        'first_name': 'Jean',
                        'last_name': 'Dupont',
                        'role': 'conducteur_travaux',
                        'is_active': True
                    },
                    {
                        'id': 'user_2',
                        'username': 'mmartin',
                        'email': 'm.martin@entreprise.fr',
                        'first_name': 'Marie',
                        'last_name': 'Martin',
                        'role': 'chef_chantier',
                        'is_active': True
                    }
                ]
            }
        
        elif endpoint == '/auth/validate' and method == 'POST':
            return {
                'valid': True,
                'user': {
                    'id': 'user_1',
                    'username': 'jdupont',
                    'email': 'j.dupont@entreprise.fr',
                    'first_name': 'Jean',
                    'last_name': 'Dupont',
                    'role': 'conducteur_travaux',
                    'tenant_id': 'tenant_123'
                }
            }
        
        return {}


# Global instance
auth_service = AuthServiceClient()