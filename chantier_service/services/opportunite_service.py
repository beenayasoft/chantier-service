from typing import Dict, Any, List, Optional
from django.conf import settings
from .base import BaseServiceClient, MockServiceMixin


class OpportuniteServiceClient(MockServiceMixin, BaseServiceClient):
    """
    Client for the opportunite-service API.
    Handles quote/opportunity data for site creation.
    """
    
    def __init__(self):
        base_url = getattr(settings, 'OPPORTUNITE_SERVICE_URL', 'http://localhost:8003')
        super().__init__(base_url, 'opportunite')
    
    def get_quote_details(self, quote_id: str) -> Optional[Dict[str, Any]]:
        """Get quote details by ID."""
        return self.get(f'/quotes/{quote_id}')
    
    def get_quote_budget_lines(self, quote_id: str) -> List[Dict[str, Any]]:
        """Get budget lines from a quote."""
        response = self.get(f'/quotes/{quote_id}/budget-lines')
        return response.get('budget_lines', []) if response else []
    
    def mark_quote_as_converted(self, quote_id: str, site_id: str) -> bool:
        """Mark a quote as converted to a construction site."""
        response = self.put(f'/quotes/{quote_id}/convert', json={'site_id': site_id})
        return response is not None
    
    def get_quotes_for_client(self, client_id: str, status: str = 'accepted') -> List[Dict[str, Any]]:
        """Get all quotes for a client."""
        params = {'client_id': client_id, 'status': status}
        response = self.get('/quotes', params=params)
        return response.get('results', []) if response else []
    
    def get_mock_data(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Return mock data for development."""
        if 'quotes/' in endpoint and method == 'GET':
            if '/budget-lines' in endpoint:
                return {
                    'budget_lines': [
                        {
                            'id': 'bl_1',
                            'category': 'Gros œuvre',
                            'description': 'Fondations et murs porteurs',
                            'quantity': 150,
                            'unit': 'm²',
                            'unit_price': 120.0,
                            'total_amount': 18000.0
                        },
                        {
                            'id': 'bl_2',
                            'category': 'Second œuvre',
                            'description': 'Cloisons et isolation',
                            'quantity': 80,
                            'unit': 'm²',
                            'unit_price': 45.0,
                            'total_amount': 3600.0
                        },
                        {
                            'id': 'bl_3',
                            'category': 'Finitions',
                            'description': 'Peinture et revêtements',
                            'quantity': 200,
                            'unit': 'm²',
                            'unit_price': 25.0,
                            'total_amount': 5000.0
                        }
                    ]
                }
            elif '/convert' in endpoint and method == 'PUT':
                return {'success': True, 'converted_at': '2024-01-15T10:30:00Z'}
            else:
                # Single quote details
                quote_id = endpoint.split('/')[-1]
                return {
                    'id': quote_id,
                    'number': f'DEVIS-2024-{quote_id[-3:]}',
                    'title': 'Rénovation maison individuelle',
                    'description': 'Rénovation complète d\'une maison de 120m²',
                    'client_id': 'client_1',
                    'client_name': 'Entreprise ABC',
                    'status': 'accepted',
                    'total_amount': 26600.0,
                    'start_date': '2024-02-01',
                    'end_date': '2024-05-31',
                    'created_at': '2024-01-10T14:30:00Z',
                    'accepted_at': '2024-01-12T09:15:00Z',
                    'address': '123 Rue de la Paix, 75001 Paris'
                }
        
        elif endpoint == '/quotes' and method == 'GET':
            return {
                'results': [
                    {
                        'id': 'quote_1',
                        'number': 'DEVIS-2024-001',
                        'title': 'Rénovation maison individuelle',
                        'client_id': 'client_1',
                        'client_name': 'Entreprise ABC',
                        'status': 'accepted',
                        'total_amount': 26600.0,
                        'created_at': '2024-01-10T14:30:00Z'
                    },
                    {
                        'id': 'quote_2',
                        'number': 'DEVIS-2024-002',
                        'title': 'Extension garage',
                        'client_id': 'client_1',
                        'client_name': 'Entreprise ABC',
                        'status': 'accepted',
                        'total_amount': 15000.0,
                        'created_at': '2024-01-08T11:20:00Z'
                    }
                ]
            }
        
        return {}


# Global instance
opportunite_service = OpportuniteServiceClient()