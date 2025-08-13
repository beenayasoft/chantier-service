from typing import Dict, Any, List, Optional
from django.conf import settings
from .base import BaseServiceClient, MockServiceMixin


class TiersServiceClient(MockServiceMixin, BaseServiceClient):
    """
    Client for the tiers-service API.
    Handles clients and subcontractors data.
    """
    
    def __init__(self):
        base_url = getattr(settings, 'TIERS_SERVICE_URL', 'http://localhost:8002')
        super().__init__(base_url, 'tiers')
    
    def get_client_details(self, client_id: str) -> Optional[Dict[str, Any]]:
        """Get client details by ID."""
        return self.get(f'/clients/{client_id}')
    
    def get_subcontractor_details(self, subcontractor_id: str) -> Optional[Dict[str, Any]]:
        """Get subcontractor details by ID."""
        return self.get(f'/subcontractors/{subcontractor_id}')
    
    def search_clients(self, query: str) -> List[Dict[str, Any]]:
        """Search clients by name or criteria."""
        response = self.get('/clients/search', params={'q': query})
        return response.get('results', []) if response else []
    
    def search_subcontractors(self, query: str, skills: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Search subcontractors by name, skills, or criteria."""
        params = {'q': query}
        if skills:
            params['skills'] = ','.join(skills)
        response = self.get('/subcontractors/search', params=params)
        return response.get('results', []) if response else []
    
    def get_mock_data(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Return mock data for development."""
        if 'clients/' in endpoint and method == 'GET':
            if '/search' in endpoint:
                return {
                    'results': [
                        {
                            'id': 'client_1',
                            'name': 'Entreprise ABC',
                            'email': 'contact@abc.fr',
                            'phone': '01.23.45.67.89',
                            'address': '123 Rue de la Paix, 75001 Paris'
                        },
                        {
                            'id': 'client_2',
                            'name': 'SAS Construction Pro',
                            'email': 'info@constructionpro.fr',
                            'phone': '01.98.76.54.32',
                            'address': '456 Avenue des Champs, 69000 Lyon'
                        }
                    ]
                }
            else:
                # Single client details
                client_id = endpoint.split('/')[-1]
                return {
                    'id': client_id,
                    'name': 'Entreprise ABC',
                    'email': 'contact@abc.fr',
                    'phone': '01.23.45.67.89',
                    'address': '123 Rue de la Paix, 75001 Paris',
                    'siret': '12345678901234',
                    'tva_number': 'FR12345678901'
                }
        
        elif 'subcontractors/' in endpoint and method == 'GET':
            if '/search' in endpoint:
                return {
                    'results': [
                        {
                            'id': 'sub_1',
                            'name': 'Plomberie Martin',
                            'email': 'martin@plomberie.fr',
                            'phone': '01.11.22.33.44',
                            'skills': ['plomberie', 'chauffage'],
                            'rating': 4.5
                        },
                        {
                            'id': 'sub_2',
                            'name': 'Électricité Durand',
                            'email': 'durand@elec.fr',
                            'phone': '01.55.66.77.88',
                            'skills': ['électricité', 'domotique'],
                            'rating': 4.8
                        }
                    ]
                }
            else:
                # Single subcontractor details
                sub_id = endpoint.split('/')[-1]
                return {
                    'id': sub_id,
                    'name': 'Plomberie Martin',
                    'email': 'martin@plomberie.fr',
                    'phone': '01.11.22.33.44',
                    'address': '789 Rue du Commerce, 75015 Paris',
                    'skills': ['plomberie', 'chauffage'],
                    'rating': 4.5,
                    'certifications': ['RGE', 'Qualibat']
                }
        
        return {}


# Global instance
tiers_service = TiersServiceClient()