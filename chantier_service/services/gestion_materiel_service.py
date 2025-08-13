from typing import Dict, Any, List, Optional
from django.conf import settings
from .base import BaseServiceClient, MockServiceMixin


class GestionMaterielServiceClient(MockServiceMixin, BaseServiceClient):
    """
    Client for the gestion-materiel-service API.
    Handles equipment availability and allocation.
    """
    
    def __init__(self):
        base_url = getattr(settings, 'GESTION_MATERIEL_SERVICE_URL', 'http://localhost:8004')
        super().__init__(base_url, 'gestion_materiel')
    
    def get_equipment_details(self, equipment_id: str) -> Optional[Dict[str, Any]]:
        """Get equipment details by ID."""
        return self.get(f'/equipment/{equipment_id}')
    
    def check_equipment_availability(self, equipment_id: str, start_date: str, end_date: str) -> bool:
        """Check if equipment is available for a given period."""
        params = {'start_date': start_date, 'end_date': end_date}
        response = self.get(f'/equipment/{equipment_id}/availability', params=params)
        return response.get('available', False) if response else False
    
    def reserve_equipment(self, equipment_id: str, site_id: str, start_date: str, end_date: str) -> Optional[str]:
        """Reserve equipment for a site and period. Returns reservation ID."""
        data = {
            'equipment_id': equipment_id,
            'site_id': site_id,
            'start_date': start_date,
            'end_date': end_date
        }
        response = self.post('/reservations', json=data)
        return response.get('reservation_id') if response else None
    
    def search_equipment(self, category: str = None, available_from: str = None, available_to: str = None) -> List[Dict[str, Any]]:
        """Search available equipment by category and availability."""
        params = {}
        if category:
            params['category'] = category
        if available_from:
            params['available_from'] = available_from
        if available_to:
            params['available_to'] = available_to
        
        response = self.get('/equipment/search', params=params)
        return response.get('results', []) if response else []
    
    def get_equipment_categories(self) -> List[Dict[str, Any]]:
        """Get all equipment categories."""
        response = self.get('/categories')
        return response.get('categories', []) if response else []
    
    def get_mock_data(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Return mock data for development."""
        if 'equipment/' in endpoint and method == 'GET':
            if '/availability' in endpoint:
                return {'available': True, 'next_available_date': None}
            else:
                # Single equipment details
                equipment_id = endpoint.split('/')[-1]
                return {
                    'id': equipment_id,
                    'name': 'Pelleteuse CAT 320D',
                    'category': 'Engins de terrassement',
                    'description': 'Pelleteuse hydraulique 20 tonnes',
                    'daily_rate': 350.0,
                    'status': 'available',
                    'location': 'Dépôt Paris Nord',
                    'specifications': {
                        'weight': '20000 kg',
                        'bucket_capacity': '1.2 m³',
                        'engine_power': '129 kW'
                    }
                }
        
        elif endpoint == '/equipment/search' and method == 'GET':
            return {
                'results': [
                    {
                        'id': 'eq_1',
                        'name': 'Pelleteuse CAT 320D',
                        'category': 'Engins de terrassement',
                        'daily_rate': 350.0,
                        'status': 'available',
                        'location': 'Dépôt Paris Nord'
                    },
                    {
                        'id': 'eq_2',
                        'name': 'Grue mobile Liebherr',
                        'category': 'Engins de levage',
                        'daily_rate': 450.0,
                        'status': 'available',
                        'location': 'Dépôt Lyon Sud'
                    },
                    {
                        'id': 'eq_3',
                        'name': 'Bétonnière 350L',
                        'category': 'Outillage',
                        'daily_rate': 25.0,
                        'status': 'available',
                        'location': 'Dépôt Paris Nord'
                    }
                ]
            }
        
        elif endpoint == '/categories' and method == 'GET':
            return {
                'categories': [
                    {'id': 'cat_1', 'name': 'Engins de terrassement'},
                    {'id': 'cat_2', 'name': 'Engins de levage'},
                    {'id': 'cat_3', 'name': 'Outillage'},
                    {'id': 'cat_4', 'name': 'Échafaudages'},
                    {'id': 'cat_5', 'name': 'Véhicules utilitaires'}
                ]
            }
        
        elif endpoint == '/reservations' and method == 'POST':
            return {
                'reservation_id': 'res_123456',
                'status': 'confirmed',
                'created_at': '2024-01-15T10:30:00Z'
            }
        
        return {}


# Global instance
gestion_materiel_service = GestionMaterielServiceClient()