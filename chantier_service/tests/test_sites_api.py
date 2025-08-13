from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django_tenants.test.cases import TenantTestCase
from django_tenants.test.client import TenantClient

from .base import TenantAPITestCase, TestTenantFactory, TenantDataSetup
from .fixtures_small import SmallCompanyFixtures
from sites.models import Site, SiteMember


class SitesAPITestCase(TenantAPITestCase):
    """Test Sites API endpoints with tenant isolation."""
    
    @classmethod
    def setUpClass(cls):
        cls.tenant = TestTenantFactory.create_small_company()
        super().setUpClass()
    
    def setUp(self):
        super().setUp()
        # Setup test data
        data_setup = TenantDataSetup(self.tenant)
        self.users = data_setup.setup_users()
        self.fixtures = SmallCompanyFixtures(self.users)
        self.fixtures.create_all_data()
    
    def test_get_sites_list(self):
        """Test GET /api/sites/ returns list of sites."""
        url = reverse('site-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)
        self.assertEqual(len(response.data['results']), 2)  # Small company has 2 sites
        
        # Check site data structure
        site_data = response.data['results'][0]
        expected_fields = ['id', 'number', 'name', 'client_name', 'status', 'progress_percentage']
        for field in expected_fields:
            self.assertIn(field, site_data)
    
    def test_get_site_detail(self):
        """Test GET /api/sites/{id}/ returns detailed site info."""
        site = self.fixtures.sites['apt_renovation']
        url = reverse('site-detail', kwargs={'pk': site.pk})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check detailed fields are present
        expected_fields = [
            'id', 'number', 'name', 'description', 'address',
            'client_id', 'client_name', 'status', 'start_date', 'end_date',
            'total_budget', 'spent_budget', 'remaining_budget', 'progress_percentage'
        ]
        for field in expected_fields:
            self.assertIn(field, response.data)
        
        self.assertEqual(response.data['name'], 'Rénovation Appartement Dupont')
        self.assertEqual(response.data['status'], 'in_progress')
    
    def test_create_site(self):
        """Test POST /api/sites/ creates new site."""
        url = reverse('site-list')
        site_data = {
            'number': 'TEST-2024-001',
            'name': 'Test Site Creation',
            'description': 'Site créé pour les tests',
            'address': '123 Test Street, Test City',
            'client_id': 'test_client_001',
            'client_name': 'Test Client',
            'status': 'planned',
            'start_date': '2024-03-01',
            'end_date': '2024-06-30'
        }
        
        response = self.client.post(url, site_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], 'Test Site Creation')
        self.assertEqual(response.data['status'], 'planned')
        
        # Verify site was created in database
        self.assertTrue(Site.objects.filter(number='TEST-2024-001').exists())
    
    def test_update_site(self):
        """Test PUT/PATCH /api/sites/{id}/ updates site."""
        site = self.fixtures.sites['apt_renovation']
        url = reverse('site-detail', kwargs={'pk': site.pk})
        
        update_data = {
            'status': 'completed',
            'description': 'Updated description'
        }
        
        response = self.client.patch(url, update_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'completed')
        self.assertEqual(response.data['description'], 'Updated description')
        
        # Verify in database
        site.refresh_from_db()
        self.assertEqual(site.status, 'completed')
    
    def test_delete_site(self):
        """Test DELETE /api/sites/{id}/ removes site."""
        site = self.fixtures.sites['bathroom_renovation']
        url = reverse('site-detail', kwargs={'pk': site.pk})
        
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        # Verify site was deleted
        self.assertFalse(Site.objects.filter(pk=site.pk).exists())
    
    def test_site_cockpit_view(self):
        """Test GET /api/sites/{id}/cockpit/ returns KPIs."""
        site = self.fixtures.sites['apt_renovation']
        url = reverse('site-cockpit', kwargs={'pk': site.pk})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check cockpit structure
        self.assertIn('site', response.data)
        self.assertIn('kpis', response.data)
        
        kpis = response.data['kpis']
        expected_kpis = ['budget_utilization', 'time_progress', 'task_completion', 'days_remaining']
        for kpi in expected_kpis:
            self.assertIn(kpi, kpis)
    
    def test_sites_filtering(self):
        """Test filtering sites by status and client."""
        url = reverse('site-list')
        
        # Filter by status
        response = self.client.get(url, {'status': 'in_progress'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        
        # Filter by client
        response = self.client.get(url, {'client_id': 'client_001'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_sites_search(self):
        """Test searching sites by text."""
        url = reverse('site-list')
        
        response = self.client.get(url, {'search': 'Dupont'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertIn('Dupont', response.data['results'][0]['name'])
        
        response = self.client.get(url, {'search': 'inexistant'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 0)
    
    def test_site_members_list(self):
        """Test GET /api/site-members/ returns members."""
        url = reverse('sitemember-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)
        self.assertGreater(len(response.data['results']), 0)
        
        # Check member data structure
        member_data = response.data['results'][0]
        expected_fields = ['id', 'site', 'user', 'user_full_name', 'role', 'permissions']
        for field in expected_fields:
            self.assertIn(field, member_data)
    
    def test_create_site_member(self):
        """Test POST /api/site-members/ adds member to site."""
        site = self.fixtures.sites['bathroom_renovation']
        url = reverse('sitemember-list')
        
        member_data = {
            'site': site.pk,
            'user': self.users['site_supervisor'].pk,
            'role': 'chef_chantier',
            'permissions': ['journal.create', 'planning.view']
        }
        
        response = self.client.post(url, member_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['role'], 'chef_chantier')
        
        # Verify member was created
        self.assertTrue(
            SiteMember.objects.filter(
                site=site,
                user=self.users['site_supervisor']
            ).exists()
        )
    
    def test_filter_site_members_by_site(self):
        """Test filtering site members by site."""
        site = self.fixtures.sites['apt_renovation']
        url = reverse('sitemember-list')
        
        response = self.client.get(url, {'site_id': site.pk})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # All returned members should belong to the specified site
        for member in response.data['results']:
            self.assertEqual(member['site'], site.pk)
    
    def test_unauthorized_access(self):
        """Test that unauthenticated requests are rejected."""
        # Remove authentication
        self.client.credentials()
        
        url = reverse('site-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_tenant_isolation(self):
        """Test that users can only see sites from their tenant."""
        # This test verifies that tenant isolation works correctly
        # Sites from other tenants should not be visible
        
        url = reverse('site-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Should only see sites from small company (2 sites)
        self.assertEqual(len(response.data['results']), 2)
        
        # Verify site numbers match small company pattern
        site_numbers = [site['number'] for site in response.data['results']]
        self.assertIn('RENO-2024-001', site_numbers)
        self.assertIn('RENO-2024-002', site_numbers)


class SitesAPIValidationTestCase(TenantAPITestCase):
    """Test API validation and error handling."""
    
    @classmethod
    def setUpClass(cls):
        cls.tenant = TestTenantFactory.create_small_company()
        super().setUpClass()
    
    def test_create_site_validation_errors(self):
        """Test validation errors when creating site with invalid data."""
        url = reverse('site-list')
        
        # Missing required fields
        invalid_data = {
            'description': 'Missing required fields'
        }
        
        response = self.client.post(url, invalid_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)  # Should have error for missing name
    
    def test_invalid_date_ranges(self):
        """Test validation for invalid date ranges."""
        url = reverse('site-list')
        
        invalid_data = {
            'number': 'INVALID-2024-001',
            'name': 'Invalid Date Range Site',
            'start_date': '2024-06-30',
            'end_date': '2024-03-01',  # End date before start date
            'status': 'planned'
        }
        
        response = self.client.post(url, invalid_data, format='json')
        
        # Should return 400 for validation error
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_duplicate_site_number(self):
        """Test that duplicate site numbers are handled."""
        # First, create a site
        url = reverse('site-list')
        site_data = {
            'number': 'DUPLICATE-2024-001',
            'name': 'First Site',
            'status': 'planned',
            'start_date': '2024-03-01',
            'end_date': '2024-06-30'
        }
        
        response1 = self.client.post(url, site_data, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        
        # Try to create another site with same number
        site_data['name'] = 'Second Site'
        response2 = self.client.post(url, site_data, format='json')
        
        # Should return validation error for duplicate number
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)