"""
Django management command to setup test data for all three tenants.
Usage: python manage.py setup_test_data
"""

from django.core.management.base import BaseCommand
from django.db import connection
from django_tenants.utils import tenant_context

from tests.base import TestTenantFactory, TenantDataSetup
from tests.fixtures_small import SmallCompanyFixtures
from tests.fixtures_medium import MediumCompanyFixtures
from tests.fixtures_large import LargeCompanyFixtures


class Command(BaseCommand):
    help = 'Setup test data for all three tenants'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--tenant',
            type=str,
            help='Setup data for specific tenant only (small, medium, large)',
            choices=['small', 'medium', 'large']
        )
        parser.add_argument(
            '--recreate',
            action='store_true',
            help='Recreate tenants if they already exist'
        )
    
    def handle(self, *args, **options):
        self.stdout.write("🚀 Starting multi-tenant test data setup...")
        
        # Create or get tenants
        small_tenant = self.get_or_create_tenant('small', TestTenantFactory.create_small_company, options.get('recreate'))
        medium_tenant = self.get_or_create_tenant('medium', TestTenantFactory.create_medium_company, options.get('recreate'))
        large_tenant = self.get_or_create_tenant('large', TestTenantFactory.create_large_company, options.get('recreate'))
        
        # Setup data based on options
        target_tenant = options.get('tenant')
        
        if not target_tenant or target_tenant == 'small':
            self.setup_tenant_fixtures(small_tenant, SmallCompanyFixtures, 'Small Company')
        
        if not target_tenant or target_tenant == 'medium':
            self.setup_tenant_fixtures(medium_tenant, MediumCompanyFixtures, 'Medium Company')
        
        if not target_tenant or target_tenant == 'large':
            self.setup_tenant_fixtures(large_tenant, LargeCompanyFixtures, 'Large Company')
        
        self.stdout.write("\n🎉 All test data setup complete!")
        self.print_access_info()
    
    def get_or_create_tenant(self, tenant_type, factory_method, recreate=False):
        """Get existing tenant or create new one."""
        from core.models import Client
        
        schema_names = {
            'small': 'small_company',
            'medium': 'medium_company', 
            'large': 'large_company'
        }
        
        schema_name = schema_names[tenant_type]
        
        try:
            tenant = Client.objects.get(schema_name=schema_name)
            if recreate:
                self.stdout.write(f"🔄 Recreating {tenant.name}...")
                tenant.delete()
                tenant = factory_method()
            else:
                self.stdout.write(f"✅ Found existing: {tenant.name}")
        except Client.DoesNotExist:
            self.stdout.write(f"📋 Creating new {tenant_type} tenant...")
            tenant = factory_method()
            self.stdout.write(f"✅ Created: {tenant.name}")
        
        return tenant
    
    def setup_tenant_fixtures(self, tenant, fixtures_class, tenant_name):
        """Setup fixtures for a specific tenant."""
        self.stdout.write(f"\n🏢 Setting up data for {tenant_name} ({tenant.schema_name})")
        
        with tenant_context(tenant):
            self.stdout.write("  👥 Creating users...")
            data_setup = TenantDataSetup(tenant)
            users = data_setup.setup_users()
            
            self.stdout.write("  🏗️ Creating fixtures...")
            fixtures = fixtures_class(users)
            fixtures.create_all_data()
            
            self.stdout.write(f"  ✅ {tenant_name} setup complete!")
            
            # Print summary
            self.print_tenant_summary(tenant_name)
    
    def print_tenant_summary(self, tenant_name):
        """Print summary of created data."""
        from sites.models import Site
        from planning.models import Task
        from budget.models import BudgetLine, Expense
        from journal.models import SiteLogEntry
        
        try:
            sites_count = Site.objects.count()
            tasks_count = Task.objects.count()
            budget_lines_count = BudgetLine.objects.count()
            expenses_count = Expense.objects.count()
            journal_entries_count = SiteLogEntry.objects.count()
            
            self.stdout.write(f"    📊 Summary: {sites_count} sites, {tasks_count} tasks, {budget_lines_count} budget lines")
            self.stdout.write(f"              {expenses_count} expenses, {journal_entries_count} journal entries")
        except Exception as e:
            self.stdout.write(f"    ⚠️ Could not generate summary: {e}")
    
    def print_access_info(self):
        """Print access information."""
        self.stdout.write("\n📌 Access URLs:")
        self.stdout.write("  • Small Company:  http://small-company.beenaya.app:8000")
        self.stdout.write("  • Medium Company: http://medium-company.beenaya.app:8000")
        self.stdout.write("  • Large Company:  http://large-company.beenaya.app:8000")
        
        self.stdout.write("\n🔑 Test Users (same for all tenants):")
        self.stdout.write("  • Manager:         manager / testpass123")
        self.stdout.write("  • Project Manager: project_manager / testpass123")
        self.stdout.write("  • Site Supervisor: site_supervisor / testpass123")
        self.stdout.write("  • Admin User:      admin_user / testpass123")
        
        self.stdout.write("\n🧪 Run tests with:")
        self.stdout.write("  python manage.py test tests/")