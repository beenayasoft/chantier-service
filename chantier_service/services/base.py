from abc import ABC, abstractmethod
import requests
from typing import Dict, Any, Optional
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


class BaseServiceClient(ABC):
    """
    Base class for all external service clients.
    Provides common functionality for HTTP requests, error handling, and authentication.
    """
    
    def __init__(self, base_url: str, service_name: str):
        self.base_url = base_url.rstrip('/')
        self.service_name = service_name
        self.session = requests.Session()
        self._setup_authentication()
    
    def _setup_authentication(self):
        """Setup authentication headers for the service."""
        # TODO: Implement proper authentication (JWT, API key, etc.)
        auth_token = getattr(settings, f'{self.service_name.upper()}_API_TOKEN', None)
        if auth_token:
            self.session.headers.update({'Authorization': f'Bearer {auth_token}'})
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Optional[Dict[Any, Any]]:
        """
        Make an HTTP request to the service.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (without base URL)
            **kwargs: Additional arguments for requests
            
        Returns:
            Response data as dict or None if error
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        try:
            response = self.session.request(method, url, timeout=30, **kwargs)
            response.raise_for_status()
            
            if response.content:
                return response.json()
            return {}
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error calling {self.service_name} service: {e}")
            return None
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> Optional[Dict[Any, Any]]:
        """Make a GET request."""
        return self._make_request('GET', endpoint, params=params)
    
    def post(self, endpoint: str, data: Optional[Dict] = None, json: Optional[Dict] = None) -> Optional[Dict[Any, Any]]:
        """Make a POST request."""
        return self._make_request('POST', endpoint, data=data, json=json)
    
    def put(self, endpoint: str, data: Optional[Dict] = None, json: Optional[Dict] = None) -> Optional[Dict[Any, Any]]:
        """Make a PUT request."""
        return self._make_request('PUT', endpoint, data=data, json=json)
    
    def delete(self, endpoint: str) -> Optional[Dict[Any, Any]]:
        """Make a DELETE request."""
        return self._make_request('DELETE', endpoint)


class MockServiceMixin:
    """
    Mixin to provide mock responses for development.
    Can be enabled via settings.USE_MOCK_SERVICES = True
    """
    
    @abstractmethod
    def get_mock_data(self, method: str, endpoint: str, **kwargs) -> Dict[Any, Any]:
        """Return mock data for the given request."""
        pass
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Optional[Dict[Any, Any]]:
        """Override to return mock data if enabled."""
        if getattr(settings, 'USE_MOCK_SERVICES', False):
            return self.get_mock_data(method, endpoint, **kwargs)
        return super()._make_request(method, endpoint, **kwargs)