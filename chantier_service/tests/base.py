from django.test import TestCase, TransactionTestCase
from django.contrib.auth.models import User
from django_tenants.test.cases import TenantTestCase
from django_tenants.test.client import TenantClient
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token
from core.models import Client, Domain


class TenantAPITestCase(TenantTestCase):
    """
    Base test case for API tests with tenant isolation.
    Extends TenantTestCase to handle multi-tenant testing.
    """
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.client = TenantClient(cls.tenant)
    
    def setUp(self):
        super().setUp()
        # Create test user and token for authentication
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')


class MultiTenantTestMixin:
    """
    Mixin to provide common tenant setup for tests.
    """
    
    @classmethod
    def setup_tenant_data(cls):
        """Setup tenant-specific test data."""
        pass
    
    def get_tenant_client(self, tenant):
        """Get authenticated client for specific tenant."""
        client = TenantClient(tenant)
        user = User.objects.create_user(
            username=f'user_{tenant.schema_name}',
            email=f'user@{tenant.schema_name}.com',
            password='testpass123'
        )
        token = Token.objects.create(user=user)
        client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')
        return client, user


class TestTenantFactory:
    """
    Factory to create test tenants with different data profiles.
    """
    
    @staticmethod
    def create_small_company():
        """Create a small construction company tenant."""
        tenant = Client.objects.create(
            schema_name='small_company',
            name='Petite Entreprise BTP',
            description='PME spécialisée en rénovation',
            company_type='SARL',
            siret='12345678901234',
            address='123 Rue des Artisans, 75015 Paris',
            phone='01.23.45.67.89',
            email='contact@petite-btp.fr'
        )
        Domain.objects.create(
            domain='small-company.beenaya.app',
            tenant=tenant,
            is_primary=True
        )
        return tenant
    
    @staticmethod
    def create_medium_company():
        """Create a medium construction company tenant."""
        tenant = Client.objects.create(
            schema_name='medium_company',
            name='Entreprise Moyenne Construction',
            description='Entreprise de construction générale',
            company_type='SAS',
            siret='98765432109876',
            address='456 Avenue du Bâtiment, 69000 Lyon',
            phone='04.56.78.90.12',
            email='info@moyenne-construction.fr'
        )
        Domain.objects.create(
            domain='medium-company.beenaya.app',
            tenant=tenant,
            is_primary=True
        )
        return tenant
    
    @staticmethod
    def create_large_company():
        """Create a large construction company tenant."""
        tenant = Client.objects.create(
            schema_name='large_company',
            name='Grande Entreprise TP',
            description='Leader régional en travaux publics',
            company_type='SA',
            siret='11223344556677',
            address='789 Boulevard de l\'Industrie, 13000 Marseille',
            phone='04.91.12.34.56',
            email='direction@grande-tp.fr'
        )
        Domain.objects.create(
            domain='large-company.beenaya.app',
            tenant=tenant,
            is_primary=True
        )
        return tenant


class TenantDataSetup:
    """
    Setup different data scenarios for each tenant.
    """
    
    def __init__(self, tenant):
        self.tenant = tenant
    
    def setup_users(self):
        """Create users with different roles for the tenant."""
        users = {}
        
        # Gérant (Manager)
        users['manager'] = User.objects.create_user(
            username='manager',
            email='manager@company.com',
            password='testpass123',
            first_name='Pierre',
            last_name='Gérant'
        )
        
        # Conducteur de travaux (Project Manager)
        users['project_manager'] = User.objects.create_user(
            username='project_manager',
            email='pm@company.com',
            password='testpass123',
            first_name='Marie',
            last_name='Conducteur'
        )
        
        # Chef de chantier (Site Supervisor)
        users['site_supervisor'] = User.objects.create_user(
            username='site_supervisor',
            email='supervisor@company.com',
            password='testpass123',
            first_name='Jean',
            last_name='Chef'
        )
        
        # Administratif (Administrative)
        users['admin_user'] = User.objects.create_user(
            username='admin_user',
            email='admin@company.com',
            password='testpass123',
            first_name='Sophie',
            last_name='Admin'
        )
        
        return users