"""
Simple test data creation command with minimal data.
Usage: python manage.py create_simple_test_data
"""

from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django_tenants.utils import tenant_context

from tests.base import TestTenantFactory


class Command(BaseCommand):
    help = 'Create simple test data to verify setup'
    
    def handle(self, *args, **options):
        self.stdout.write("🚀 Creating simple test data...")
        
        # Create small company tenant
        try:
            from core.models import Client
            tenant = Client.objects.get(schema_name='small_company')
            self.stdout.write("✅ Found existing small company tenant")
        except Client.DoesNotExist:
            tenant = TestTenantFactory.create_small_company()
            self.stdout.write("✅ Created small company tenant")
        
        # Setup simple data
        with tenant_context(tenant):
            self.create_users()
            self.create_simple_site()
        
        self.stdout.write("🎉 Simple test data created!")
        self.stdout.write("📌 Access: http://small-company.beenaya.app:8000")
        self.stdout.write("🔑 User: manager / testpass123")
    
    def create_users(self):
        """Create basic test users."""
        self.stdout.write("  👥 Creating users...")
        
        # Delete existing users if any
        User.objects.all().delete()
        
        # Create manager
        User.objects.create_user(
            username='manager',
            email='manager@company.com',
            password='testpass123',
            first_name='Pierre',
            last_name='Gérant'
        )
        
        # Create project manager
        User.objects.create_user(
            username='project_manager',
            email='pm@company.com',
            password='testpass123',
            first_name='Marie',
            last_name='Conducteur'
        )
        
        self.stdout.write("    ✅ Users created")
    
    def create_simple_site(self):
        """Create one simple site."""
        self.stdout.write("  🏗️ Creating site...")
        
        from sites.models import Site
        
        # Delete existing sites
        Site.objects.all().delete()
        
        # Create simple site
        site = Site.objects.create(
            number='TEST-2024-001',
            name='Site de Test Simple',
            description='Site créé pour tester la configuration',
            address='123 Rue de Test, 75001 Paris',
            client_id='client_test',
            status='planning',
            planned_start_date=date.today() + timedelta(days=7),
            planned_end_date=date.today() + timedelta(days=90),
            overall_progress=0.0
        )
        
        self.stdout.write(f"    ✅ Site created: {site.name}")
        
        # Create simple site member
        from sites.models import SiteMember
        
        manager = User.objects.get(username='manager')
        SiteMember.objects.create(
            site=site,
            user=manager,
            role='directeur_projet',
            start_date=date.today()
        )
        
        self.stdout.write("    ✅ Site member added")