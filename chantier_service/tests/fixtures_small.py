from datetime import date, timedelta
from django.contrib.auth.models import User
from sites.models import Site, SiteMember
from planning.models import Phase, Task
from budget.models import BudgetLine, Expense


class SmallCompanyFixtures:
    """
    Fixtures for small company - 2 small renovation projects.
    Focus: Simple residential renovations, basic planning.
    """
    
    def __init__(self, users):
        self.users = users
        self.sites = {}
        self.phases = {}
        self.tasks = {}
        self.budget_lines = {}
    
    def create_sites(self):
        """Create 2 small renovation sites."""
        # Site 1: Apartment renovation
        self.sites['apt_renovation'] = Site.objects.create(
            number='RENO-2024-001',
            name='Rénovation Appartement Dupont',
            description='Rénovation complète appartement 60m²',
            address='12 Rue de la Paix, 75001 Paris',
            client_id='client_001',
            source_opportunity_id='DEVIS-2024-001',
            status='in_progress',
            planned_start_date=date.today() - timedelta(days=30),
            planned_end_date=date.today() + timedelta(days=45),
            actual_start_date=date.today() - timedelta(days=30),
            overall_progress=60.0
        )
        
        # Site 2: Bathroom renovation
        self.sites['bathroom_renovation'] = Site.objects.create(
            number='RENO-2024-002',
            name='Rénovation Salle de Bain Martin',
            description='Rénovation salle de bain avec douche italienne',
            address='45 Avenue des Champs, 75008 Paris',
            client_id='client_002',
            source_opportunity_id='DEVIS-2024-002',
            status='planning',
            planned_start_date=date.today() + timedelta(days=15),
            planned_end_date=date.today() + timedelta(days=30),
            overall_progress=0.0
        )
        
        return self.sites
    
    def create_site_members(self):
        """Assign users to sites."""
        # Apartment renovation team
        SiteMember.objects.create(
            site=self.sites['apt_renovation'],
            user=self.users['project_manager'],
            role='conducteur_travaux',
            start_date=date.today() - timedelta(days=30)
        )
        
        SiteMember.objects.create(
            site=self.sites['apt_renovation'],
            user=self.users['site_supervisor'],
            role='chef_chantier',
            start_date=date.today() - timedelta(days=30)
        )
        
        # Bathroom renovation team
        SiteMember.objects.create(
            site=self.sites['bathroom_renovation'],
            user=self.users['project_manager'],
            role='conducteur_travaux',
            start_date=date.today() + timedelta(days=15)
        )
    
    def create_planning(self):
        """Create phases and tasks for apartment renovation."""
        site = self.sites['apt_renovation']
        
        # Phase 1: Démolition
        self.phases['demolition'] = Phase.objects.create(
            site=site,
            name='Démolition',
            description='Démolition des cloisons et revêtements',
            start_date=date.today() - timedelta(days=30),
            end_date=date.today() - timedelta(days=25),
            planned_start_date=date.today() - timedelta(days=30),
            planned_end_date=date.today() - timedelta(days=25),
            actual_start_date=date.today() - timedelta(days=30),
            actual_end_date=date.today() - timedelta(days=25),
            status='completed',
            order=1,
            progress_percentage=100
        )
        
        # Phase 2: Gros œuvre
        self.phases['structural'] = Phase.objects.create(
            site=site,
            name='Gros œuvre',
            description='Travaux de structure et maçonnerie',
            start_date=date.today() - timedelta(days=24),
            end_date=date.today() + timedelta(days=5),
            planned_start_date=date.today() - timedelta(days=24),
            planned_end_date=date.today() + timedelta(days=5),
            actual_start_date=date.today() - timedelta(days=24),
            status='in_progress',
            order=2,
            progress_percentage=60
        )
        
        # Phase 3: Second œuvre
        self.phases['finishing'] = Phase.objects.create(
            site=site,
            name='Second œuvre',
            description='Électricité, plomberie, isolation',
            start_date=date.today() + timedelta(days=6),
            end_date=date.today() + timedelta(days=30),
            planned_start_date=date.today() + timedelta(days=6),
            planned_end_date=date.today() + timedelta(days=30),
            status='not_started',
            order=3,
            progress_percentage=0
        )
        
        # Tasks for structural phase
        self.tasks['wall_building'] = Task.objects.create(
            phase=self.phases['structural'],
            name='Construction cloison séparative',
            description='Construction mur séparatif cuisine/salon',
            start_date=date.today() - timedelta(days=20),
            end_date=date.today() - timedelta(days=15),
            planned_start_date=date.today() - timedelta(days=20),
            planned_end_date=date.today() - timedelta(days=15),
            actual_start_date=date.today() - timedelta(days=20),
            actual_end_date=date.today() - timedelta(days=15),
            status='completed',
            priority='high',
            assigned_user=self.users['site_supervisor'],
            estimated_hours=40,
            actual_hours=42,
            progress_percentage=100
        )
        
        self.tasks['floor_prep'] = Task.objects.create(
            phase=self.phases['structural'],
            name='Préparation sol',
            description='Ragréage et préparation du sol',
            start_date=date.today() - timedelta(days=5),
            end_date=date.today() + timedelta(days=2),
            planned_start_date=date.today() - timedelta(days=5),
            planned_end_date=date.today() + timedelta(days=2),
            actual_start_date=date.today() - timedelta(days=5),
            status='in_progress',
            priority='medium',
            assigned_user=self.users['site_supervisor'],
            estimated_hours=24,
            actual_hours=15,
            progress_percentage=70
        )
    
    def create_budget(self):
        """Create budget lines and expenses for apartment renovation."""
        site = self.sites['apt_renovation']
        
        # Budget lines
        self.budget_lines['demolition'] = BudgetLine.objects.create(
            site=site,
            category='Démolition',
            description='Démolition cloisons et revêtements',
            budgeted_amount=2500.00,
            actual_amount=2650.00,
            unit='forfait',
            quantity=1,
            unit_price=2500.00,
            progress_percentage=100
        )
        
        self.budget_lines['masonry'] = BudgetLine.objects.create(
            site=site,
            category='Gros œuvre',
            description='Maçonnerie et cloisons',
            budgeted_amount=8000.00,
            actual_amount=4800.00,
            unit='m²',
            quantity=20,
            unit_price=400.00,
            progress_percentage=60
        )
        
        self.budget_lines['materials'] = BudgetLine.objects.create(
            site=site,
            category='Matériaux',
            description='Matériaux divers',
            budgeted_amount=5000.00,
            actual_amount=3200.00,
            unit='forfait',
            quantity=1,
            unit_price=5000.00,
            progress_percentage=64
        )
        
        # Expenses
        Expense.objects.create(
            site=site,
            budget_line=self.budget_lines['demolition'],
            description='Location benne à gravats',
            amount=350.00,
            expense_date=date.today() - timedelta(days=28),
            expense_type='equipment',
            supplier='Location Pro',
            invoice_reference='LP-2024-001',
            is_validated=True,
            validated_by=self.users['manager']
        )
        
        Expense.objects.create(
            site=site,
            budget_line=self.budget_lines['materials'],
            description='Achat briques et mortier',
            amount=1200.00,
            expense_date=date.today() - timedelta(days=15),
            expense_type='materials',
            supplier='Point P',
            invoice_reference='PP-2024-0123',
            is_validated=True,
            validated_by=self.users['project_manager']
        )
        
        Expense.objects.create(
            site=site,
            budget_line=self.budget_lines['materials'],
            description='Outillage spécialisé',
            amount=450.00,
            expense_date=date.today() - timedelta(days=10),
            expense_type='equipment',
            supplier='Castorama Pro',
            invoice_reference='CAST-2024-456',
            is_validated=False
        )
    
    def create_all_data(self):
        """Create all test data for small company."""
        self.create_sites()
        self.create_site_members()
        self.create_planning()
        self.create_budget()
        return self