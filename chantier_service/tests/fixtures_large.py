from datetime import date, timedelta
from django.contrib.auth.models import User
from sites.models import Site, SiteMember
from planning.models import Phase, Task, TaskDependency
from budget.models import BudgetLine, Expense
from resources.models import ResourceAllocation, TeamComposition, TeamMember
from journal.models import SiteLogEntry, SitePhoto, SiteDocument, ActivityLog


class LargeCompanyFixtures:
    """
    Fixtures for large company - 5 complex infrastructure projects.
    Focus: Massive projects, extensive documentation, complex workflows.
    """
    
    def __init__(self, users):
        self.users = users
        self.sites = {}
        self.extensive_data = True
    
    def create_sites(self):
        """Create 5 large-scale infrastructure projects."""
        # Site 1: Bridge construction
        self.sites['bridge'] = Site.objects.create(
            number='INFRA-2024-201',
            name='Construction Pont Autoroutier',
            description='Construction pont autoroutier 200m avec 2 voies',
            address='Autoroute A7, Sortie 15, 13000 Marseille',
            client_id='client_201',
            client_name='Conseil Départemental 13',
            quote_id='DEVIS-2024-201',
            quote_number='DEVIS-2024-201',
            status='in_progress',
            start_date=date.today() - timedelta(days=180),
            end_date=date.today() + timedelta(days=365),
            actual_start_date=date.today() - timedelta(days=180)
        )
        
        # Site 2: Shopping center
        self.sites['shopping_center'] = Site.objects.create(
            number='COMM-2024-202',
            name='Centre Commercial Les Palmiers',
            description='Construction centre commercial 5000m² avec parking',
            address='Zone Commerciale Nord, 13015 Marseille',
            client_id='client_202',
            client_name='Immobilier Commercial Sud',
            quote_id='DEVIS-2024-202',
            quote_number='DEVIS-2024-202',
            status='in_progress',
            start_date=date.today() - timedelta(days=240),
            end_date=date.today() + timedelta(days=300),
            actual_start_date=date.today() - timedelta(days=240)
        )
        
        # Site 3: Hospital wing
        self.sites['hospital'] = Site.objects.create(
            number='SANTE-2024-203',
            name='Extension Hôpital Saint-Joseph',
            description='Nouvelle aile chirurgie 2000m² avec équipements médicaux',
            address='Hôpital Saint-Joseph, 13008 Marseille',
            client_id='client_203',
            client_name='AP-HM',
            quote_id='DEVIS-2024-203',
            quote_number='DEVIS-2024-203',
            status='planned',
            start_date=date.today() + timedelta(days=60),
            end_date=date.today() + timedelta(days=540)
        )
        
        # Site 4: Residential complex
        self.sites['residential'] = Site.objects.create(
            number='RESID-2024-204',
            name='Résidence Les Oliviers',
            description='Complexe résidentiel 80 logements avec espaces verts',
            address='Quartier Euromed, 13002 Marseille',
            client_id='client_204',
            client_name='Promocil Habitat',
            quote_id='DEVIS-2024-204',
            quote_number='DEVIS-2024-204',
            status='completed',
            start_date=date.today() - timedelta(days=540),
            end_date=date.today() - timedelta(days=30),
            actual_start_date=date.today() - timedelta(days=540),
            actual_end_date=date.today() - timedelta(days=20)
        )
        
        # Site 5: Industrial facility
        self.sites['industrial'] = Site.objects.create(
            number='INDUS-2024-205',
            name='Usine Agroalimentaire Provence',
            description='Construction usine 3000m² avec ligne de production',
            address='Zone Industrielle Fos, 13270 Fos-sur-Mer',
            client_id='client_205',
            client_name='Provence Alimentaire',
            quote_id='DEVIS-2024-205',
            quote_number='DEVIS-2024-205',
            status='in_progress',
            start_date=date.today() - timedelta(days=90),
            end_date=date.today() + timedelta(days=270)
        )
        
        return self.sites
    
    def create_extensive_site_teams(self):
        """Create comprehensive site team assignments."""
        # Bridge project - Full management team
        bridge_roles = [
            ('manager', 'directeur_projet', ['site.manage', 'budget.manage', 'planning.view']),
            ('project_manager', 'conducteur_travaux', ['planning.manage', 'budget.view', 'resources.manage']),
            ('site_supervisor', 'chef_chantier', ['journal.create', 'planning.view', 'resources.view']),
            ('admin_user', 'administratif', ['budget.view', 'journal.view', 'documents.manage'])
        ]
        
        for user_key, role, permissions in bridge_roles:
            SiteMember.objects.create(
                site=self.sites['bridge'],
                user=self.users[user_key],
                role=role,
                permissions=permissions
            )
        
        # Shopping center - Similar structure
        for user_key, role, permissions in bridge_roles:
            SiteMember.objects.create(
                site=self.sites['shopping_center'],
                user=self.users[user_key],
                role=role,
                permissions=permissions
            )
        
        # Industrial - Technical focus
        SiteMember.objects.create(
            site=self.sites['industrial'],
            user=self.users['project_manager'],
            role='chef_projet_technique',
            permissions=['planning.manage', 'resources.manage', 'technical.validate']
        )
    
    def create_extensive_journal(self):
        """Create extensive journal entries for bridge project."""
        site = self.sites['bridge']
        
        # Daily entries for the last 60 days
        weather_patterns = ['sunny', 'cloudy', 'rainy', 'stormy', 'windy', 'fog']
        
        for i in range(60):
            entry_date = date.today() - timedelta(days=i)
            weather = weather_patterns[i % len(weather_patterns)]
            
            # Vary staff count based on project phase
            base_staff = 15
            variation = (i % 10) - 5
            internal_staff = max(8, base_staff + variation)
            subcontractor_staff = max(5, 10 + (i % 6) - 3)
            
            work_description = self._generate_work_description(i)
            events = self._generate_events(i)
            
            log_entry = SiteLogEntry.objects.create(
                site=site,
                author=self.users['site_supervisor'],
                entry_date=entry_date,
                weather=weather,
                temperature_min=12 + (i % 15),
                temperature_max=22 + (i % 12),
                internal_staff_count=internal_staff,
                subcontractor_staff_count=subcontractor_staff,
                work_performed=work_description,
                events_remarks=events,
                equipment_used='Grue mobile 50T, bétonnière 500L, coffrage métallique, foreuse hydraulique',
                visitors='Maîtrise d\'ouvrage' if i % 14 == 0 else ('Bureau d\'études' if i % 21 == 0 else '')
            )
            
            # Add photos for some entries
            if i % 7 == 0:  # Photos every week
                SitePhoto.objects.create(
                    log_entry=log_entry,
                    title=f'Avancement pilier {(i//7) % 4 + 1}',
                    description=f'État d\'avancement du pilier après {i} jours de travaux',
                    document_id=f'photo_{site.id}_{i}',
                    filename=f'bridge_progress_{entry_date.strftime("%Y%m%d")}.jpg',
                    latitude=43.2965 + (i % 100) * 0.0001,
                    longitude=5.3698 + (i % 100) * 0.0001
                )
            
            # Add activity logs for important events
            if i % 10 == 0:  # Major milestone every 10 days
                ActivityLog.objects.create(
                    site=site,
                    activity_type='milestone',
                    title=f'Étape {i//10 + 1} - Pilier {(i//10) % 4 + 1}',
                    description=f'Finalisation du pilier {(i//10) % 4 + 1} du pont autoroutier',
                    user=self.users['project_manager'],
                    is_important=True
                )
    
    def _generate_work_description(self, day_index):
        """Generate realistic work descriptions based on construction phases."""
        phase = day_index // 20  # Change phase every 20 days
        
        descriptions = [
            # Phase 0: Foundation work
            [
                "Excavation des fondations du pilier 1. Évacuation de 120m³ de terre.",
                "Coulage semelle de fondation pilier 1. 45m³ de béton C25/30.",
                "Mise en place armatures pilier 1. Contrôle géomètre effectué.",
                "Coffrage du pilier 1 jusqu'à 2m de hauteur.",
            ],
            # Phase 1: Pillar construction
            [
                "Poursuites coulage pilier 1. Décoffrage niveau +2m.",
                "Coffrage niveau +4m pilier 1. Contrôle verticalité OK.",
                "Finition pilier 1. Début préparation pilier 2.",
                "Excavation fondations pilier 2 terminée.",
            ],
            # Phase 2: Deck preparation
            [
                "Mise en place prédalles tablier. Grue 50T opérationnelle.",
                "Pose poutrelles métalliques travée 1. Alignement vérifié.",
                "Coffrage tablier travée 1. Préparation ferraillage.",
                "Ferraillage tablier en cours. Contrôle bureau d'études prévu demain.",
            ],
            # Phase 3: Deck construction
            [
                "Coulage béton tablier travée 1. 180m³ coulés.",
                "Décoffrage tablier travée 1. Cure béton en cours.",
                "Finitions tablier. Préparation étanchéité.",
                "Pose étanchéité tablier. Tests d'étanchéité prévus.",
            ]
        ]
        
        phase_descriptions = descriptions[min(phase, len(descriptions) - 1)]
        return phase_descriptions[day_index % len(phase_descriptions)]
    
    def _generate_events(self, day_index):
        """Generate realistic events and remarks."""
        if day_index % 30 == 0:
            return "Réunion de chantier hebdomadaire avec maîtrise d'ouvrage. Point d'avancement satisfaisant."
        elif day_index % 15 == 0:
            return "Visite inspection bureau de contrôle. Validation conformité travaux."
        elif day_index % 45 == 0:
            return "Retard livraison béton (1h). Rattrapage programmé samedi matin."
        elif day_index % 7 == 0:
            return "Contrôle qualité hebdomadaire. Résultats conformes aux spécifications."
        else:
            return "RAS. Conditions météo favorables. Équipe au complet."
    
    def create_massive_budget(self):
        """Create detailed budget for shopping center."""
        site = self.sites['shopping_center']
        
        # Comprehensive budget categories with realistic amounts
        categories = [
            ('Terrassement', 180000, 'Excavation générale et préparation terrain 5000m²'),
            ('Fondations', 320000, 'Fondations profondes et radier général'),
            ('Structure béton', 580000, 'Ossature béton armé et planchers'),
            ('Charpente métallique', 420000, 'Charpente métallique et couverture bac acier'),
            ('Maçonnerie', 240000, 'Murs périphériques et cloisons'),
            ('Étanchéité', 120000, 'Étanchéité toiture et terrasses accessibles'),
            ('Électricité générale', 290000, 'Installation électrique HT/BT complète'),
            ('Électricité spécialisée', 150000, 'Éclairage architectural et sécurité'),
            ('Plomberie', 200000, 'Plomberie sanitaire et sprinklage'),
            ('Chauffage', 180000, 'Système de chauffage central'),
            ('Climatisation', 250000, 'CVC et ventilation mécanique'),
            ('Ascenseurs', 160000, '4 ascenseurs + 2 monte-charges'),
            ('Revêtements sols', 190000, 'Carrelage, résine, moquette selon zones'),
            ('Peinture', 110000, 'Peinture et finitions murales'),
            ('Menuiseries extérieures', 280000, 'Façades vitrées et portes automatiques'),
            ('Menuiseries intérieures', 140000, 'Portes, cloisons mobiles'),
            ('Équipements spéciaux', 200000, 'Escalators et équipements commerciaux'),
            ('VRD', 150000, 'Voiries et réseaux divers'),
            ('Espaces verts', 80000, 'Aménagements paysagers'),
            ('Signalétique', 60000, 'Signalétique et éclairage extérieur'),
        ]
        
        for category, base_amount, description in categories:
            # Simulate realistic progress and spending patterns
            progress = self._calculate_realistic_progress(category, site)
            actual_amount = self._calculate_actual_spending(base_amount, progress, category)
            
            budget_line = BudgetLine.objects.create(
                site=site,
                category=category,
                description=description,
                budgeted_amount=base_amount,
                actual_amount=actual_amount,
                unit='forfait',
                quantity=1,
                unit_price=base_amount,
                progress_percentage=progress
            )
            
            # Add some expenses for active budget lines
            if progress > 0:
                self._create_expenses_for_budget_line(budget_line, actual_amount)
    
    def _calculate_realistic_progress(self, category, site):
        """Calculate realistic progress based on project timeline and category."""
        # Shopping center is 240 days into construction, 540 days total
        project_progress = 240 / 540 * 100  # ~44%
        
        # Different categories progress at different rates
        category_factors = {
            'Terrassement': 1.5,  # Early phase, should be mostly done
            'Fondations': 1.3,
            'Structure béton': 1.1,
            'Charpente métallique': 0.9,
            'Maçonnerie': 0.8,
            'Électricité générale': 0.7,
            'Plomberie': 0.7,
            'Revêtements sols': 0.3,
            'Peinture': 0.2,
            'Menuiseries intérieures': 0.4,
            'Équipements spéciaux': 0.1,
        }
        
        factor = category_factors.get(category, 1.0)
        progress = min(100, project_progress * factor)
        return max(0, progress)
    
    def _calculate_actual_spending(self, budgeted, progress, category):
        """Calculate realistic actual spending with some variance."""
        base_spending = budgeted * (progress / 100)
        
        # Add some realistic variance
        variance_factors = {
            'Terrassement': 1.1,  # Often over budget
            'Structure béton': 1.05,
            'Électricité générale': 0.95,  # Often under budget initially
            'Peinture': 0.9,
        }
        
        variance = variance_factors.get(category, 1.0)
        return base_spending * variance
    
    def _create_expenses_for_budget_line(self, budget_line, total_actual):
        """Create realistic expenses for a budget line."""
        if total_actual <= 0:
            return
        
        # Create 2-5 expenses per budget line
        num_expenses = min(5, max(2, int(total_actual / 20000)))
        
        suppliers = [
            'Lafarge Bétons', 'Point P', 'Leroy Merlin Pro', 'Rexel',
            'Saint-Gobain', 'Bouygues Énergies', 'SPIE', 'Vinci Energies'
        ]
        
        expense_types = ['materials', 'labor', 'equipment', 'subcontractor']
        
        remaining_amount = total_actual
        
        for i in range(num_expenses):
            if remaining_amount <= 0:
                break
            
            # Last expense gets remaining amount, others get proportional
            if i == num_expenses - 1:
                amount = remaining_amount
            else:
                amount = remaining_amount / (num_expenses - i) * (0.8 + 0.4 * (i % 3) / 2)
            
            Expense.objects.create(
                site=budget_line.site,
                budget_line=budget_line,
                description=f'{budget_line.category} - Lot {i+1}',
                amount=round(amount, 2),
                expense_date=date.today() - timedelta(days=30 + i*15),
                expense_type=expense_types[i % len(expense_types)],
                supplier=suppliers[i % len(suppliers)],
                invoice_reference=f'{suppliers[i % len(suppliers)][:3].upper()}-2024-{1000+i}',
                is_validated=i < num_expenses - 1,  # Last expense not validated yet
                validated_by=self.users['manager'] if i < num_expenses - 1 else None
            )
            
            remaining_amount -= amount
    
    def create_complex_resource_management(self):
        """Create complex resource allocation scenarios."""
        # Large equipment allocations for bridge project
        bridge_equipment = [
            ('crane_100t', 'Grue mobile 100 tonnes', 30, 90),
            ('concrete_pump', 'Pompe à béton 52m', 15, 60),
            ('drill_rig', 'Foreuse hydraulique', 0, 30),
            ('truck_mixer', 'Camion toupie 8m³', 20, 80),
        ]
        
        for eq_id, eq_name, start_offset, duration in bridge_equipment:
            ResourceAllocation.objects.create(
                site=self.sites['bridge'],
                resource_type='equipment',
                equipment_id=eq_id,
                equipment_name=eq_name,
                start_date=date.today() - timedelta(days=start_offset),
                end_date=date.today() + timedelta(days=duration),
                notes=f'Allocation exclusive pour pont autoroutier'
            )
        
        # Subcontractor teams for shopping center
        subcontractors = [
            ('elec_industrial', 'Électricité Industrielle Sud', 'Électricité HT/BT', 60, 120),
            ('hvac_expert', 'Climatisation Expert', 'CVC et ventilation', 30, 90),
            ('elevators_co', 'Ascenseurs & Co', 'Installation ascenseurs', 90, 60),
            ('security_systems', 'Systèmes Sécurité Pro', 'Système de sécurité', 100, 40),
        ]
        
        for sub_id, sub_name, description, start_offset, duration in subcontractors:
            ResourceAllocation.objects.create(
                site=self.sites['shopping_center'],
                resource_type='subcontractor',
                subcontractor_id=sub_id,
                subcontractor_name=sub_name,
                start_date=date.today() - timedelta(days=start_offset),
                end_date=date.today() + timedelta(days=duration),
                notes=f'{description} - {sub_name}'
            )
    
    def create_comprehensive_documentation(self):
        """Create extensive documentation for projects."""
        # Bridge project documents
        bridge_docs = [
            ('Plans d\'exécution', 'Architectural', 'plans_execution_pont.dwg', 'Plan détaillé du pont autoroutier'),
            ('Étude de sol', 'Technique', 'etude_sol_g12.pdf', 'Rapport géotechnique complet'),
            ('Dossier béton', 'Technique', 'dossier_beton_c35.pdf', 'Spécifications béton C35/45'),
            ('Plan de phasage', 'Planning', 'phasage_construction.pdf', 'Planning détaillé de construction'),
            ('Certificat CE', 'Qualité', 'certificat_ce_acier.pdf', 'Certificat conformité acier de construction'),
            ('PV réception', 'Administrative', 'pv_reception_fondations.pdf', 'Procès-verbal réception fondations'),
        ]
        
        for title, doc_type, filename, description in bridge_docs:
            SiteDocument.objects.create(
                site=self.sites['bridge'],
                title=title,
                description=description,
                document_type=doc_type,
                document_id=f'bridge_{filename}',
                filename=filename,
                file_size=1024 * (100 + len(title) * 10),  # Simulated file size
                uploaded_by=self.users['project_manager'],
                is_public=doc_type in ['Administrative', 'Planning'],
                tags=[doc_type.lower(), 'pont', 'infrastructure']
            )
        
        # Shopping center documents
        shopping_docs = [
            ('Permis de construire', 'Administrative', 'permis_construire.pdf', 'Permis de construire validé'),
            ('Plans architecte', 'Architectural', 'plans_archi_centre.dwg', 'Plans architecturaux complets'),
            ('Calculs structure', 'Technique', 'calculs_structure.pdf', 'Notes de calculs structure'),
            ('Dossier sécurité incendie', 'Sécurité', 'dossier_securite.pdf', 'Dossier sécurité incendie'),
        ]
        
        for title, doc_type, filename, description in shopping_docs:
            SiteDocument.objects.create(
                site=self.sites['shopping_center'],
                title=title,
                description=description,
                document_type=doc_type,
                document_id=f'shopping_{filename}',
                filename=filename,
                file_size=1024 * (80 + len(title) * 8),
                uploaded_by=self.users['admin_user'],
                is_public=True,
                tags=[doc_type.lower(), 'commercial', 'centre']
            )
    
    def create_all_data(self):
        """Create all test data for large company."""
        self.create_sites()
        self.create_extensive_site_teams()
        self.create_extensive_journal()
        self.create_massive_budget()
        self.create_complex_resource_management()
        self.create_comprehensive_documentation()
        return self