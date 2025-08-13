from datetime import date, timedelta
from django.contrib.auth.models import User
from sites.models import Site, SiteMember
from planning.models import Phase, Task, TaskDependency
from budget.models import BudgetLine, Expense
from resources.models import ResourceAllocation, TeamComposition, TeamMember


class MediumCompanyFixtures:
    """
    Fixtures for medium company - 3 varied projects.
    Focus: Complex planning with dependencies, team management.
    """
    
    def __init__(self, users):
        self.users = users
        self.sites = {}
        self.teams = {}
        self.phases = {}
        self.tasks = {}
    
    def create_sites(self):
        """Create 3 medium-scale projects."""
        # Site 1: Office building renovation
        self.sites['office_building'] = Site.objects.create(
            number='RENO-2024-101',
            name='Rénovation Immeuble Bureau',
            description='Rénovation complète immeuble 500m²',
            address='100 Avenue de la République, 69000 Lyon',
            client_id='client_101',
            client_name='SAS Immobilier Lyon',
            quote_id='DEVIS-2024-101',
            quote_number='DEVIS-2024-101',
            status='in_progress',
            start_date=date.today() - timedelta(days=60),
            end_date=date.today() + timedelta(days=90),
            actual_start_date=date.today() - timedelta(days=60)
        )
        
        # Site 2: House extension
        self.sites['house_extension'] = Site.objects.create(
            number='EXT-2024-102',
            name='Extension Maison Individuelle',
            description='Extension 40m² avec terrasse',
            address='25 Rue du Progrès, 69100 Villeurbanne',
            client_id='client_102',
            client_name='Famille Rousseau',
            quote_id='DEVIS-2024-102',
            quote_number='DEVIS-2024-102',
            status='planned',
            start_date=date.today() + timedelta(days=30),
            end_date=date.today() + timedelta(days=120)
        )
        
        # Site 3: Commercial space
        self.sites['commercial_space'] = Site.objects.create(
            number='COM-2024-103',
            name='Aménagement Local Commercial',
            description='Aménagement restaurant 200m²',
            address='15 Place Bellecour, 69002 Lyon',
            client_id='client_103',
            client_name='Restaurant Le Gourmet',
            quote_id='DEVIS-2024-103',
            quote_number='DEVIS-2024-103',
            status='completed',
            start_date=date.today() - timedelta(days=120),
            end_date=date.today() - timedelta(days=15),
            actual_start_date=date.today() - timedelta(days=120),
            actual_end_date=date.today() - timedelta(days=10)
        )
        
        return self.sites
    
    def create_site_members(self):
        """Assign team members to sites with specific roles."""
        # Office building - Full team
        for user_role, permissions in [
            ('manager', ['site.view', 'budget.view', 'planning.view']),
            ('project_manager', ['planning.manage', 'budget.manage', 'resources.manage']),
            ('site_supervisor', ['journal.create', 'planning.view', 'resources.view']),
            ('admin_user', ['budget.view', 'journal.view'])
        ]:
            SiteMember.objects.create(
                site=self.sites['office_building'],
                user=self.users[user_role],
                role=user_role,
                permissions=permissions
            )
        
        # House extension - Smaller team
        SiteMember.objects.create(
            site=self.sites['house_extension'],
            user=self.users['project_manager'],
            role='conducteur_travaux',
            permissions=['planning.manage', 'budget.view']
        )
        
        SiteMember.objects.create(
            site=self.sites['house_extension'],
            user=self.users['site_supervisor'],
            role='chef_chantier',
            permissions=['journal.create', 'planning.view']
        )
    
    def create_teams(self):
        """Create predefined teams."""
        # Team 1: Renovation specialists
        self.teams['renovation'] = TeamComposition.objects.create(
            name='Équipe Rénovation',
            description='Spécialistes en rénovation d\'intérieur',
            standard_equipment_ids=['drill_001', 'saw_002', 'ladder_003'],
            is_active=True
        )
        
        TeamMember.objects.create(
            team=self.teams['renovation'],
            user=self.users['project_manager'],
            role='Chef d\'équipe',
            is_leader=True
        )
        
        TeamMember.objects.create(
            team=self.teams['renovation'],
            user=self.users['site_supervisor'],
            role='Maçon',
            is_leader=False
        )
        
        # Team 2: Finishing specialists
        self.teams['finishing'] = TeamComposition.objects.create(
            name='Équipe Finitions',
            description='Spécialistes en second œuvre et finitions',
            standard_equipment_ids=['paint_001', 'tools_002'],
            is_active=True
        )
        
        TeamMember.objects.create(
            team=self.teams['finishing'],
            user=self.users['site_supervisor'],
            role='Chef finition',
            is_leader=True
        )
        
        TeamMember.objects.create(
            team=self.teams['finishing'],
            user=self.users['admin_user'],
            role='Peintre',
            is_leader=False
        )
    
    def create_complex_planning(self):
        """Create complex planning with dependencies."""
        site = self.sites['office_building']
        
        # Phase 1: Préparation
        self.phases['preparation'] = Phase.objects.create(
            site=site,
            name='Préparation',
            description='Démolition et préparation',
            start_date=date.today() - timedelta(days=60),
            end_date=date.today() - timedelta(days=45),
            planned_start_date=date.today() - timedelta(days=60),
            planned_end_date=date.today() - timedelta(days=45),
            actual_start_date=date.today() - timedelta(days=60),
            actual_end_date=date.today() - timedelta(days=45),
            status='completed',
            order=1,
            progress_percentage=100
        )
        
        # Phase 2: Structure
        self.phases['structure'] = Phase.objects.create(
            site=site,
            name='Structure',
            description='Travaux de structure',
            start_date=date.today() - timedelta(days=44),
            end_date=date.today() + timedelta(days=15),
            planned_start_date=date.today() - timedelta(days=44),
            planned_end_date=date.today() + timedelta(days=15),
            actual_start_date=date.today() - timedelta(days=44),
            status='in_progress',
            order=2,
            progress_percentage=75
        )
        
        # Phase 3: Équipements
        self.phases['equipment'] = Phase.objects.create(
            site=site,
            name='Équipements',
            description='Installation équipements techniques',
            start_date=date.today() + timedelta(days=16),
            end_date=date.today() + timedelta(days=60),
            planned_start_date=date.today() + timedelta(days=16),
            planned_end_date=date.today() + timedelta(days=60),
            status='not_started',
            order=3,
            progress_percentage=0
        )
        
        # Tasks with complex dependencies
        self.tasks['demo_floor1'] = Task.objects.create(
            phase=self.phases['preparation'],
            name='Démolition étage 1',
            description='Démolition complète du premier étage',
            start_date=date.today() - timedelta(days=60),
            end_date=date.today() - timedelta(days=55),
            planned_start_date=date.today() - timedelta(days=60),
            planned_end_date=date.today() - timedelta(days=55),
            actual_start_date=date.today() - timedelta(days=60),
            actual_end_date=date.today() - timedelta(days=55),
            status='completed',
            priority='high',
            assigned_user=self.users['site_supervisor'],
            estimated_hours=80,
            actual_hours=85,
            progress_percentage=100
        )
        
        self.tasks['demo_floor2'] = Task.objects.create(
            phase=self.phases['preparation'],
            name='Démolition étage 2',
            description='Démolition complète du deuxième étage',
            start_date=date.today() - timedelta(days=54),
            end_date=date.today() - timedelta(days=48),
            planned_start_date=date.today() - timedelta(days=54),
            planned_end_date=date.today() - timedelta(days=48),
            actual_start_date=date.today() - timedelta(days=54),
            actual_end_date=date.today() - timedelta(days=48),
            status='completed',
            priority='high',
            assigned_user=self.users['site_supervisor'],
            estimated_hours=80,
            actual_hours=78,
            progress_percentage=100
        )
        
        self.tasks['structure_reinforcement'] = Task.objects.create(
            phase=self.phases['structure'],
            name='Renforcement structure',
            description='Renforcement des poutres porteuses',
            start_date=date.today() - timedelta(days=44),
            end_date=date.today() - timedelta(days=30),
            planned_start_date=date.today() - timedelta(days=44),
            planned_end_date=date.today() - timedelta(days=30),
            actual_start_date=date.today() - timedelta(days=44),
            actual_end_date=date.today() - timedelta(days=30),
            status='completed',
            priority='critical',
            assigned_user=self.users['project_manager'],
            estimated_hours=120,
            actual_hours=125,
            progress_percentage=100
        )
        
        self.tasks['new_partitions'] = Task.objects.create(
            phase=self.phases['structure'],
            name='Nouvelles cloisons',
            description='Construction des nouvelles cloisons',
            start_date=date.today() - timedelta(days=25),
            end_date=date.today() + timedelta(days=10),
            planned_start_date=date.today() - timedelta(days=25),
            planned_end_date=date.today() + timedelta(days=10),
            actual_start_date=date.today() - timedelta(days=25),
            status='in_progress',
            priority='high',
            assigned_user=self.users['site_supervisor'],
            estimated_hours=160,
            actual_hours=90,
            progress_percentage=60
        )
        
        # Create task dependencies
        TaskDependency.objects.create(
            predecessor=self.tasks['demo_floor1'],
            successor=self.tasks['demo_floor2'],
            dependency_type='finish_to_start',
            lag_days=1
        )
        
        TaskDependency.objects.create(
            predecessor=self.tasks['demo_floor2'],
            successor=self.tasks['structure_reinforcement'],
            dependency_type='finish_to_start',
            lag_days=2
        )
        
        TaskDependency.objects.create(
            predecessor=self.tasks['structure_reinforcement'],
            successor=self.tasks['new_partitions'],
            dependency_type='finish_to_start',
            lag_days=3
        )
    
    def create_resource_allocations(self):
        """Create resource allocations with potential conflicts."""
        # Allocate renovation team to office building
        ResourceAllocation.objects.create(
            site=self.sites['office_building'],
            task=self.tasks['new_partitions'],
            resource_type='personnel',
            user=self.users['site_supervisor'],
            start_date=date.today() - timedelta(days=25),
            end_date=date.today() + timedelta(days=10),
            notes='Chef d\'équipe sur nouvelles cloisons'
        )
        
        # Equipment allocation
        ResourceAllocation.objects.create(
            site=self.sites['office_building'],
            resource_type='equipment',
            equipment_id='crane_001',
            equipment_name='Grue mobile 25T',
            start_date=date.today() - timedelta(days=20),
            end_date=date.today() + timedelta(days=5),
            notes='Grue pour levage éléments lourds'
        )
        
        # Subcontractor allocation
        ResourceAllocation.objects.create(
            site=self.sites['commercial_space'],
            resource_type='subcontractor',
            subcontractor_id='sub_001',
            subcontractor_name='Électricité Moderne SARL',
            start_date=date.today() - timedelta(days=90),
            end_date=date.today() - timedelta(days=60),
            notes='Installation électrique complète restaurant'
        )
        
        # Create a resource conflict (same user on different sites)
        ResourceAllocation.objects.create(
            site=self.sites['house_extension'],
            resource_type='personnel',
            user=self.users['site_supervisor'],
            start_date=date.today() + timedelta(days=5),
            end_date=date.today() + timedelta(days=15),
            notes='Supervision extension - CONFLIT POTENTIEL'
        )
    
    def create_varied_budget(self):
        """Create varied budget scenarios."""
        # Office building - Large budget with overruns
        site = self.sites['office_building']
        
        categories = [
            ('Démolition', 15000, 16500, 100),
            ('Structure', 45000, 32000, 75),
            ('Électricité', 25000, 8000, 35),
            ('Plomberie', 18000, 12000, 70),
            ('Revêtements', 30000, 0, 0),
        ]
        
        for category, budgeted, actual, progress in categories:
            BudgetLine.objects.create(
                site=site,
                category=category,
                description=f'Travaux {category.lower()} immeuble bureau',
                budgeted_amount=budgeted,
                actual_amount=actual,
                unit='forfait',
                quantity=1,
                unit_price=budgeted,
                progress_percentage=progress
            )
        
        # Commercial space - Completed project with final costs
        site = self.sites['commercial_space']
        
        BudgetLine.objects.create(
            site=site,
            category='Aménagement',
            description='Aménagement complet restaurant',
            budgeted_amount=80000,
            actual_amount=85200,
            unit='m²',
            quantity=200,
            unit_price=400,
            progress_percentage=100
        )
        
        BudgetLine.objects.create(
            site=site,
            category='Cuisine professionnelle',
            description='Installation cuisine et équipements',
            budgeted_amount=120000,
            actual_amount=118500,
            unit='forfait',
            quantity=1,
            unit_price=120000,
            progress_percentage=100
        )
    
    def create_all_data(self):
        """Create all test data for medium company."""
        self.create_sites()
        self.create_site_members()
        self.create_teams()
        self.create_complex_planning()
        self.create_resource_allocations()
        self.create_varied_budget()
        return self