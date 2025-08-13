# Guide de Tests - Chantier Service

## Vue d'ensemble

Ce guide décrit la stratégie de tests complète pour le `chantier-service` avec son architecture multi-tenant. Les tests couvrent 3 tenants différents avec des profils de données variés pour valider tous les scénarios d'usage.

## Architecture de Tests

### 🏢 Trois Tenants de Test

#### 1. **Small Company** (`small_company`)
- **Profil** : Petite entreprise BTP spécialisée en rénovation
- **Données** : 2 projets simples (appartement, salle de bain)
- **Focus** : Tests de base, CRUD simple, workflows élémentaires

#### 2. **Medium Company** (`medium_company`) 
- **Profil** : Entreprise moyenne avec projets variés
- **Données** : 3 projets complexes avec équipes prédéfinies
- **Focus** : Planification complexe, dépendances, gestion d'équipes

#### 3. **Large Company** (`large_company`)
- **Profil** : Grande entreprise TP avec projets d'infrastructure
- **Données** : 5 projets massifs avec documentation extensive
- **Focus** : Gros volumes, journal détaillé, budgets complexes

## Structure des Tests

```
tests/
├── __init__.py
├── base.py                  # Classes de base pour tests multi-tenant
├── fixtures_small.py        # Données petite entreprise
├── fixtures_medium.py       # Données entreprise moyenne  
├── fixtures_large.py        # Données grande entreprise
├── setup_test_data.py       # Script de setup des données
├── test_sites_api.py        # Tests API Sites
├── postman_collection.py    # Génération collection Postman
└── ...                      # Autres tests d'endpoints
```

## Données de Test par Tenant

### Small Company - Profil Rénovation
**Sites créés :**
- **Appartement Dupont** (60m², en cours, phase gros œuvre)
- **Salle de bain Martin** (planifié, douche italienne)

**Caractéristiques :**
- Planning simple en 3 phases
- Budget 15.5K€ avec quelques dépenses
- 2 tâches actives avec progression
- Équipe réduite (chef + superviseur)

### Medium Company - Profil Construction
**Sites créés :**
- **Immeuble Bureau** (500m², en cours, multi-phases)
- **Extension Maison** (40m², planifié)
- **Local Commercial** (200m², terminé)

**Caractéristiques :**
- Planification complexe avec dépendances
- 2 équipes prédéfinies (Rénovation, Finitions)
- Allocations de ressources avec conflits
- Budget catégorisé avec variances

### Large Company - Profil Infrastructure
**Sites créés :**
- **Pont Autoroutier** (200m, en cours, 18 mois)
- **Centre Commercial** (5000m², en cours, budget 4M€)
- **Extension Hôpital** (2000m², planifié)
- **Résidence 80 logements** (terminé)
- **Usine Agroalimentaire** (3000m², en cours)

**Caractéristiques :**
- Journal quotidien sur 60 jours (pont)
- Budget détaillé 20 catégories (centre commercial)
- Équipements lourds et sous-traitants
- Documentation extensive avec photos

## Tests Automatisés

### Tests Unitaires

#### TenantAPITestCase
Classe de base héritant de `TenantTestCase` pour l'isolation tenant :

```python
class TenantAPITestCase(TenantTestCase):
    @classmethod
    def setUpClass(cls):
        cls.tenant = TestTenantFactory.create_small_company()
        super().setUpClass()
        cls.client = TenantClient(cls.tenant)
```

#### Tests d'Endpoints
Chaque module API dispose de tests complets :

**Sites API (`test_sites_api.py`)**
- ✅ CRUD complet (Create, Read, Update, Delete)
- ✅ Vue cockpit avec KPIs
- ✅ Filtrage par statut et client
- ✅ Recherche textuelle
- ✅ Gestion des membres
- ✅ Validation des données
- ✅ Isolation tenant

**Couverture similaire pour :**
- Planning API (phases, tâches, dépendances)
- Budget API (lignes budgétaires, dépenses)
- Resources API (allocations, équipes)
- Journal API (entrées, photos, documents)

### Commandes de Test

```bash
# Setup des données de test
cd chantier_service
python tests/setup_test_data.py

# Lancer tous les tests
python manage.py test tests/

# Tests spécifiques
python manage.py test tests.test_sites_api
python manage.py test tests.test_sites_api.SitesAPITestCase.test_tenant_isolation

# Tests avec coverage
coverage run --source='.' manage.py test tests/
coverage report
coverage html
```

## Tests Manuels avec Postman

### Collection Postman Générée

La collection Postman est générée automatiquement via `postman_collection.py` :

```bash
cd chantier_service/tests
python postman_collection.py
```

**Génère :** `Chantier_Service_API_Tests.postman_collection.json`

### Structure de la Collection

#### 🔐 **Authentication**
- Get Token - Small Company
- Get Token - Medium Company  
- Get Token - Large Company

#### 🏗️ **Sites Management**
- List All Sites
- Get Site Details
- Create New Site
- Site Cockpit View
- Filter/Search Sites

#### 📋 **Planning Management**
- List Phases/Tasks
- Update Task Progress
- Create Dependencies

#### 💰 **Budget Management**
- Budget Summary
- List Budget Lines/Expenses
- Create Expenses

#### 👥 **Resource Management**
- List Allocations
- Check Conflicts
- Team Management

#### 📔 **Site Journal**
- Journal Entries
- Activity Feed
- Documents

#### 🏢 **Multi-Tenant Scenarios**
- Small Company Workflow
- Medium Company Resources
- Large Company Data

### Variables Postman

```json
{
  "base_url": "http://localhost:8000",
  "small_company_url": "http://small-company.beenaya.app:8000",
  "medium_company_url": "http://medium-company.beenaya.app:8000", 
  "large_company_url": "http://large-company.beenaya.app:8000",
  "auth_token": "{{auto-set-by-auth}}",
  "site_id": "{{auto-set-by-list}}",
  "phase_id": "{{auto-set-by-phases}}",
  "task_id": "{{auto-set-by-tasks}}"
}
```

## Scénarios de Test

### Scénario 1 : Isolation Multi-Tenant
**Objectif** : Vérifier que les données sont isolées entre tenants

1. Se connecter au tenant Small Company
2. Lister les sites → Doit voir 2 sites uniquement
3. Se connecter au tenant Medium Company  
4. Lister les sites → Doit voir 3 sites différents
5. Vérifier qu'aucun croisement de données

### Scénario 2 : Workflow Complet PME
**Tenant** : Small Company
**Objectif** : Tester le workflow d'une petite entreprise

1. **Auth** : Se connecter avec `manager / testpass123`
2. **Sites** : Consulter l'appartement Dupont en cours
3. **Cockpit** : Vérifier KPIs (budget 60%, temps 40%, tâches 35%)
4. **Planning** : Voir phase "Gros œuvre" en cours
5. **Budget** : Consulter dépenses validées/non-validées
6. **Journal** : Créer nouvelle entrée quotidienne

### Scénario 3 : Gestion Complexe Ressources
**Tenant** : Medium Company
**Objectif** : Tester gestion avancée des ressources

1. **Teams** : Lister équipes prédéfinies
2. **Conflicts** : Détecter conflit superviseur sur 2 sites
3. **Planning** : Voir dépendances tâches immeuble bureau
4. **Allocation** : Affecter équipe complète à nouveau site

### Scénario 4 : Projets d'Infrastructure
**Tenant** : Large Company  
**Objectif** : Tester gros volumes et complexité

1. **Journal** : Parcourir 60 jours d'entrées pont
2. **Budget** : Analyser budget 4M€ centre commercial
3. **Documents** : Consulter documentation technique
4. **Resources** : Voir allocations équipements lourds

## Tests de Performance

### Tests de Charge

```python
# Test avec gros volumes (Large Company)
def test_large_journal_performance(self):
    """Vérifier que 60 entrées de journal se chargent rapidement."""
    start_time = time.time()
    response = self.client.get('/api/site-log-entries/?site_id=1')
    elapsed = time.time() - start_time
    
    self.assertEqual(response.status_code, 200)
    self.assertLess(elapsed, 2.0)  # Moins de 2 secondes
    self.assertEqual(len(response.data['results']), 20)  # Pagination
```

### Tests de Montée en Charge
- Simulation 100 utilisateurs simultanés
- Tests sur chaque tenant avec données volumineuses
- Vérification temps de réponse < 2s

## Tests d'Intégration

### Base de Données
- Vérification création automatique schémas tenant
- Tests migrations sur tous les schémas
- Intégrité référentielle multi-tenant

### APIs Externes
- Mocks des services externes configurés
- Tests avec services réels en environnement de dev
- Gestion des pannes de services

## Environnements de Test

### Local Development
```bash
# Configuration locale
DATABASES = {
    'default': {
        'ENGINE': 'django_tenants.postgresql_backend',
        'NAME': 'chantier_test',
        'TEST': {'NAME': 'test_chantier'}
    }
}
USE_MOCK_SERVICES = True
```

### CI/CD Pipeline
```yaml
# .github/workflows/tests.yml
- name: Run Tests
  run: |
    python manage.py migrate_schemas --shared
    python manage.py migrate_schemas
    python tests/setup_test_data.py
    python manage.py test
```

### Staging
- Base réelle avec données anonymisées
- Tests end-to-end avec vrais services
- Tests de performance sous charge

## Métriques de Test

### Couverture de Code
**Objectif** : >90% de couverture

```bash
coverage report --show-missing
# Modules principaux :
# sites/models.py      98%
# sites/views.py       95%
# planning/models.py   97%
# budget/views.py      93%
```

### Métriques de Performance
- **Temps de réponse API** : <500ms (médiane)
- **Temps de setup tenant** : <2s
- **Requêtes DB par endpoint** : <10

### Critères de Succès
- ✅ Tous les tests passent sur 3 tenants
- ✅ Isolation tenant vérifiée
- ✅ Performance acceptable sous charge
- ✅ Couverture code >90%
- ✅ Tests Postman 100% validés

## Exécution des Tests

### 1. Préparation Environnement
```bash
# Installation dépendances
pip install -r requirements.txt
pip install coverage factory-boy

# Setup base de données
createdb chantier_test
python manage.py migrate_schemas --shared
python manage.py migrate_schemas
```

### 2. Setup Données de Test
```bash
python tests/setup_test_data.py
# ✅ Créé 3 tenants avec données complètes
```

### 3. Tests Automatisés
```bash
# Tests complets avec couverture
coverage run --source='.' manage.py test tests/
coverage html  # Rapport dans htmlcov/

# Tests par module
python manage.py test tests.test_sites_api
python manage.py test tests.test_planning_api
```

### 4. Tests Postman
```bash
# Génération collection
python tests/postman_collection.py

# Import dans Postman et exécution manuelle
# Ou via Newman (CLI Postman)
newman run Chantier_Service_API_Tests.postman_collection.json
```

## Utilisateurs de Test

**Identiques sur tous les tenants :**
- `manager` / `testpass123` (Gérant)
- `project_manager` / `testpass123` (Conducteur travaux)  
- `site_supervisor` / `testpass123` (Chef chantier)
- `admin_user` / `testpass123` (Administratif)

## URLs de Test

- **Small Company** : `http://small-company.beenaya.app:8000`
- **Medium Company** : `http://medium-company.beenaya.app:8000`
- **Large Company** : `http://large-company.beenaya.app:8000`

Cette stratégie de tests garantit une validation complète de l'architecture multi-tenant avec des scénarios réalistes pour chaque type d'entreprise de construction.