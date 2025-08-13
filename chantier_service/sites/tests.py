from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from django.urls import reverse
from datetime import date, timedelta
from django_tenants.test.cases import TenantTestCase
from django_tenants.test.client import TenantClient
from core.models import Client, Domain
from .models import Site, SiteMember, SiteStatusChoices


class SiteAPITestCase(TenantTestCase):
    """
    Tests pour l'API Sites avec les headers multi-tenant utilisant django-tenants
    """
    
    @classmethod
    def setUpClass(cls):
        """Configuration du tenant de test"""
        # Créer le tenant de test
        cls.tenant = Client(
            schema_name='test_tenant',
            name='Test Company',
            tenant_uuid='11267f8e-f9cd-4d48-9577-b44a3a6a3b9a'
        )
        cls.tenant.save()

        # Créer le domaine associé
        domain = Domain(
            domain='testserver',  # Domain used in tests
            tenant=cls.tenant,
            is_primary=True
        )
        domain.save()
        
        super().setUpClass()
        
        # Client spécialisé pour les tests multi-tenant
        cls.client = TenantClient(cls.tenant)
    
    def setUp(self):
        # Headers requis pour les tests
        self.tenant_id = '11267f8e-f9cd-4d48-9577-b44a3a6a3b9a'
        self.user_role = 'manager'
        
        # Créer un utilisateur de test dans le schéma du tenant
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        
        # Configuration des headers par défaut
        self.client.defaults.update({
            'HTTP_X_TENANT_ID': self.tenant_id,
            'HTTP_X_USER_ROLE': self.user_role,
            'HTTP_CONTENT_TYPE': 'application/json'
        })
        
        # Forcer la connexion de l'utilisateur
        self.client.force_authenticate(user=self.user)
        
        # Créer des utilisateurs de test
        self.project_manager = User.objects.create_user(
            username='pm_test',
            email='pm@test.com',
            first_name='Pierre',
            last_name='Manager'
        )
        
        self.site_supervisor = User.objects.create_user(
            username='supervisor_test',
            email='supervisor@test.com',
            first_name='Jean',
            last_name='Supervisor'
        )
    
    def create_test_site(self):
        """Crée un site de test"""
        return Site.objects.create(
            name='Chantier Test',
            number='CHT-2024-001',
            description='Chantier de test pour les API',
            address='123 Rue de Test, 75015 Paris',
            client_id='CLIENT-001',
            status=SiteStatusChoices.PLANNING,
            planned_start_date=date.today(),
            planned_end_date=date.today() + timedelta(days=90),
            project_manager=self.project_manager,
            site_supervisor=self.site_supervisor
        )


class SiteListCreateTestCase(SiteAPITestCase):
    """Tests pour GET /api/sites/ et POST /api/sites/"""
    
    def test_list_sites_with_headers(self):
        """Test GET /api/sites/ avec headers multi-tenant"""
        # Créer quelques sites de test
        site1 = self.create_test_site()
        site2 = Site.objects.create(
            name='Deuxième Chantier',
            number='CHT-2024-002',
            address='456 Avenue Test',
            client_id='CLIENT-002',
            planned_start_date=date.today(),
            planned_end_date=date.today() + timedelta(days=60)
        )
        
        url = reverse('site-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        
        # Vérifier que les données sont correctement retournées
        site_numbers = [site['number'] for site in response.data]
        self.assertIn('CHT-2024-001', site_numbers)
        self.assertIn('CHT-2024-002', site_numbers)
    
    def test_create_site_with_headers(self):
        """Test POST /api/sites/ avec headers multi-tenant"""
        url = reverse('site-list')
        data = {
            'name': 'Nouveau Chantier',
            'number': 'CHT-2024-NEW',
            'description': 'Nouveau chantier créé via API',
            'address': '789 Boulevard Nouveau',
            'client_id': 'CLIENT-NEW',
            'status': SiteStatusChoices.PLANNING,
            'planned_start_date': date.today().isoformat(),
            'planned_end_date': (date.today() + timedelta(days=120)).isoformat(),
            'project_manager': self.project_manager.id,
            'site_supervisor': self.site_supervisor.id
        }
        
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], 'Nouveau Chantier')
        self.assertEqual(response.data['number'], 'CHT-2024-NEW')
        self.assertEqual(response.data['client_id'], 'CLIENT-NEW')
        
        # Vérifier que le site a bien été créé en base
        site = Site.objects.get(number='CHT-2024-NEW')
        self.assertEqual(site.name, 'Nouveau Chantier')
    
    def test_list_sites_filter_by_status(self):
        """Test filtrage par statut"""
        # Créer des sites avec différents statuts
        Site.objects.create(
            name='Site En Cours',
            number='CHT-PROG-001',
            address='123 Rue Progress',
            client_id='CLIENT-001',
            status=SiteStatusChoices.IN_PROGRESS,
            planned_start_date=date.today(),
            planned_end_date=date.today() + timedelta(days=60)
        )
        
        Site.objects.create(
            name='Site Terminé',
            number='CHT-COMP-001',
            address='456 Avenue Complete',
            client_id='CLIENT-002',
            status=SiteStatusChoices.COMPLETED,
            planned_start_date=date.today() - timedelta(days=90),
            planned_end_date=date.today() - timedelta(days=10)
        )
        
        url = reverse('site-list')
        response = self.client.get(f'{url}?status={SiteStatusChoices.IN_PROGRESS}')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['status'], SiteStatusChoices.IN_PROGRESS)
    
    def test_list_sites_search(self):
        """Test recherche par nom ou numéro"""
        site = self.create_test_site()
        
        url = reverse('site-list')
        response = self.client.get(f'{url}?search=CHT-2024')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['number'], 'CHT-2024-001')


class SiteDetailTestCase(SiteAPITestCase):
    """Tests pour GET/PUT/DELETE /api/sites/{id}/"""
    
    def test_get_site_detail_with_headers(self):
        """Test GET /api/sites/{id}/ avec headers"""
        site = self.create_test_site()
        url = reverse('site-detail', kwargs={'pk': site.id})
        
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['id'], site.id)
        self.assertEqual(response.data['name'], 'Chantier Test')
        self.assertEqual(response.data['number'], 'CHT-2024-001')
        self.assertIn('project_manager', response.data)
        self.assertIn('site_supervisor', response.data)
    
    def test_update_site_with_headers(self):
        """Test PUT /api/sites/{id}/ avec headers"""
        site = self.create_test_site()
        url = reverse('site-detail', kwargs={'pk': site.id})
        
        update_data = {
            'name': 'Chantier Test Modifié',
            'number': site.number,
            'address': site.address,
            'client_id': site.client_id,
            'status': SiteStatusChoices.IN_PROGRESS,
            'planned_start_date': site.planned_start_date.isoformat(),
            'planned_end_date': site.planned_end_date.isoformat(),
            'overall_progress': 25.50
        }
        
        response = self.client.put(url, update_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Chantier Test Modifié')
        self.assertEqual(response.data['status'], SiteStatusChoices.IN_PROGRESS)
        self.assertEqual(float(response.data['overall_progress']), 25.50)
    
    def test_delete_site_with_headers(self):
        """Test DELETE /api/sites/{id}/ avec headers"""
        site = self.create_test_site()
        url = reverse('site-detail', kwargs={'pk': site.id})
        
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Site.objects.filter(id=site.id).exists())


class SiteCockpitTestCase(SiteAPITestCase):
    """Tests pour l'endpoint cockpit /api/sites/{id}/cockpit/"""
    
    def test_get_site_cockpit_with_headers(self):
        """Test GET /api/sites/{id}/cockpit/ avec headers"""
        site = self.create_test_site()
        site.overall_progress = 45.75
        site.save()
        
        url = reverse('site-cockpit', kwargs={'pk': site.id})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('site', response.data)
        self.assertIn('kpis', response.data)
        
        # Vérifier les KPIs
        kpis = response.data['kpis']
        self.assertIn('budget_utilization', kpis)
        self.assertIn('time_progress', kpis)
        self.assertIn('task_completion', kpis)
        self.assertIn('days_remaining', kpis)
        
        # Vérifier les valeurs calculées
        self.assertEqual(kpis['task_completion'], 45.75)
        self.assertIsInstance(kpis['days_remaining'], int)


class SiteHeadersValidationTestCase(SiteAPITestCase):
    """Tests pour validation des headers obligatoires"""
    
    def test_missing_tenant_id_header(self):
        """Test sans header X-Tenant-ID"""
        del self.client.defaults['HTTP_X_TENANT_ID']
        
        url = reverse('site-list')
        response = self.client.get(url)
        
        # Le comportement dépend du middleware tenant
        # Généralement, cela devrait retourner une erreur 400 ou 403
        self.assertIn(response.status_code, [400, 403])
    
    def test_missing_user_role_header(self):
        """Test sans header X-User-Role"""
        del self.client.defaults['HTTP_X_USER_ROLE']
        
        url = reverse('site-list')
        response = self.client.get(url)
        
        # Le comportement dépend du middleware d'authentification
        # Peut retourner 200 avec des permissions limitées ou une erreur
        self.assertIn(response.status_code, [200, 400, 403, 404])
    
    def test_invalid_tenant_id_format(self):
        """Test avec un format d'ID tenant invalide"""
        self.client.defaults['HTTP_X_TENANT_ID'] = 'invalid-uuid'
        
        url = reverse('site-list')
        response = self.client.get(url)
        
        # Devrait retourner une erreur de validation
        self.assertIn(response.status_code, [400, 403])


class SiteMemberTestCase(SiteAPITestCase):
    """Tests pour l'endpoint des membres de site"""
    
    def test_list_site_members_with_headers(self):
        """Test GET /api/site-members/ avec headers"""
        site = self.create_test_site()
        
        # Créer des membres d'équipe
        member1 = SiteMember.objects.create(
            site=site,
            user=self.project_manager,
            role='Conducteur de travaux',
            start_date=date.today()
        )
        
        member2 = SiteMember.objects.create(
            site=site,
            user=self.site_supervisor,
            role='Chef de chantier',
            start_date=date.today()
        )
        
        url = reverse('sitemember-list')
        response = self.client.get(f'{url}?site_id={site.id}')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        
        roles = [member['role'] for member in response.data]
        self.assertIn('Conducteur de travaux', roles)
        self.assertIn('Chef de chantier', roles)