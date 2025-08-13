"""
Script to setup test data for all three tenants.
Run this script to populate the database with realistic test data.
"""

from django.core.management.base import BaseCommand
from django.db import connection
from django_tenants.utils import tenant_context

from tests.base import TestTenantFactory, TenantDataSetup
from tests.fixtures_small import SmallCompanyFixtures
from tests.fixtures_medium import MediumCompanyFixtures
from tests.fixtures_large import LargeCompanyFixtures


def setup_tenant_fixtures(tenant, fixtures_class):
    """Setup fixtures for a specific tenant."""
    print(f"\n🏢 Setting up data for {tenant.name} ({tenant.schema_name})")
    
    with tenant_context(tenant):
        print("  👥 Creating users...")
        data_setup = TenantDataSetup(tenant)
        users = data_setup.setup_users()
        
        print("  🏗️ Creating fixtures...")
        fixtures = fixtures_class(users)
        fixtures.create_all_data()
        
        print(f"  ✅ {tenant.name} setup complete!")
        
        # Print summary
        from sites.models import Site
        from planning.models import Task
        from budget.models import BudgetLine, Expense
        from journal.models import SiteLogEntry
        
        sites_count = Site.objects.count()
        tasks_count = Task.objects.count()
        budget_lines_count = BudgetLine.objects.count()
        expenses_count = Expense.objects.count()
        journal_entries_count = SiteLogEntry.objects.count()
        
        print(f"    📊 Summary: {sites_count} sites, {tasks_count} tasks, {budget_lines_count} budget lines")
        print(f"              {expenses_count} expenses, {journal_entries_count} journal entries")


def create_all_tenants_and_data():
    """Create all tenants and populate them with test data."""
    print("🚀 Starting multi-tenant test data setup...")
    
    # Create tenants in public schema
    print("\n📋 Creating tenants...")
    
    small_tenant = TestTenantFactory.create_small_company()
    print(f"  ✅ Created: {small_tenant.name}")
    
    medium_tenant = TestTenantFactory.create_medium_company()
    print(f"  ✅ Created: {medium_tenant.name}")
    
    large_tenant = TestTenantFactory.create_large_company()
    print(f"  ✅ Created: {large_tenant.name}")
    
    # Setup fixtures for each tenant
    setup_tenant_fixtures(small_tenant, SmallCompanyFixtures)
    setup_tenant_fixtures(medium_tenant, MediumCompanyFixtures)
    setup_tenant_fixtures(large_tenant, LargeCompanyFixtures)
    
    print("\n🎉 All test data setup complete!")
    print("\n📌 Access URLs:")
    print(f"  • Small Company:  http://small-company.beenaya.app:8000")
    print(f"  • Medium Company: http://medium-company.beenaya.app:8000")
    print(f"  • Large Company:  http://large-company.beenaya.app:8000")
    
    print("\n🔑 Test Users (same for all tenants):")
    print(f"  • Manager:         manager / testpass123")
    print(f"  • Project Manager: project_manager / testpass123")
    print(f"  • Site Supervisor: site_supervisor / testpass123")
    print(f"  • Admin User:      admin_user / testpass123")


class Command(BaseCommand):
    """Django management command to setup test data."""
    help = 'Setup test data for all three tenants'
    
    def handle(self, *args, **options):
        create_all_tenants_and_data()


if __name__ == "__main__":
    # Can be run directly as a script
    create_all_tenants_and_data()