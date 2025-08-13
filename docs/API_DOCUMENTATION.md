# Documentation API - Chantier Service

## Vue d'ensemble

Le `chantier-service` est un microservice Django développé pour la plateforme Beenaya, spécialisé dans la gestion de chantiers de construction pour les PME du BTP. Il expose une API REST complète basée sur Django REST Framework (DRF) avec une architecture multi-tenant.

## Architecture Multi-Tenant

### Principe

L'architecture multi-tenant utilise `django-tenants` pour isoler les données de chaque entreprise cliente dans des schémas PostgreSQL séparés :

- **Schéma public** : Contient les modèles partagés (`core.Client`, `core.Domain`)
- **Schémas tenant** : Chaque entreprise dispose de son propre schéma avec ses données isolées

### Configuration

```python
SHARED_APPS = [
    'django_tenants',
    'django.contrib.admin', 
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'core'  # Contient le modèle Tenant
]

TENANT_APPS = [
    'sites',      # Gestion des chantiers
    'planning',   # Planification et tâches
    'budget',     # Suivi budgétaire
    'resources',  # Allocation des ressources
    'journal',    # Journal de chantier
]
```

### Routage Tenant

Le routage s'effectue via les domaines/sous-domaines :
- `entreprise-a.beenaya.app` → Schéma `entreprise_a`
- `entreprise-b.beenaya.app` → Schéma `entreprise_b`

## Applications Django

### 1. Core (SHARED_APP)
**Modèles principaux :**
- `Client` (TenantMixin) - Représente chaque entreprise
- `Domain` (DomainMixin) - Liaison domaines/tenants
- `TenantAwareModel` - Classe de base pour l'isolation automatique

### 2. Sites (TENANT_APP)
**Modèles :** `Site`, `SiteMember`
**Responsabilité :** Gestion des chantiers et de leurs membres

### 3. Planning (TENANT_APP)  
**Modèles :** `Phase`, `Task`, `TaskDependency`
**Responsabilité :** Planification des travaux et gestion des dépendances

### 4. Budget (TENANT_APP)
**Modèles :** `BudgetLine`, `Expense`
**Responsabilité :** Suivi budgétaire et gestion des dépenses

### 5. Resources (TENANT_APP)
**Modèles :** `ResourceAllocation`, `TeamComposition`, `TeamMember`
**Responsabilité :** Allocation personnel, matériel et sous-traitants

### 6. Journal (TENANT_APP)
**Modèles :** `SiteLogEntry`, `SitePhoto`, `SiteDocument`, `ActivityLog`
**Responsabilité :** Journal quotidien et documentation de chantier

## Endpoints API Exposés

### Sites API

#### Endpoints principaux
```
GET    /api/sites/                    # Liste des chantiers
POST   /api/sites/                    # Créer un chantier
GET    /api/sites/{id}/               # Détail d'un chantier
PUT    /api/sites/{id}/               # Modifier un chantier
DELETE /api/sites/{id}/               # Supprimer un chantier

GET    /api/sites/{id}/cockpit/       # Vue cockpit du chantier
GET    /api/sites/dashboard/          # Dashboard général
```

#### Filtres et recherche
- `?status=in_progress` - Filtrer par statut
- `?client_id=123` - Filtrer par client
- `?search=renovation` - Recherche textuelle

#### Membres de chantier
```
GET    /api/site-members/             # Liste des membres
POST   /api/site-members/             # Affecter un membre
PUT    /api/site-members/{id}/        # Modifier l'affectation
DELETE /api/site-members/{id}/        # Retirer un membre
```

### Planning API

#### Phases
```
GET    /api/phases/                   # Liste des phases
POST   /api/phases/                   # Créer une phase
GET    /api/phases/{id}/              # Détail d'une phase
PUT    /api/phases/{id}/              # Modifier une phase
DELETE /api/phases/{id}/              # Supprimer une phase

POST   /api/phases/reorder/           # Réorganiser les phases
```

#### Tâches
```
GET    /api/tasks/                    # Liste des tâches
POST   /api/tasks/                    # Créer une tâche
GET    /api/tasks/{id}/               # Détail d'une tâche
PUT    /api/tasks/{id}/               # Modifier une tâche
DELETE /api/tasks/{id}/               # Supprimer une tâche

PATCH  /api/tasks/{id}/update_progress/ # Mettre à jour le pourcentage
```

#### Dépendances
```
GET    /api/task-dependencies/        # Liste des dépendances
POST   /api/task-dependencies/        # Créer une dépendance
DELETE /api/task-dependencies/{id}/   # Supprimer une dépendance
```

#### Filtres spécifiques
- `?site_id=123` - Filtrer par chantier
- `?phase_id=456` - Filtrer par phase
- `?status=in_progress` - Filtrer par statut
- `?assigned_user=789` - Filtrer par utilisateur assigné

### Budget API

#### Lignes budgétaires
```
GET    /api/budget-lines/             # Liste des lignes budgétaires
POST   /api/budget-lines/             # Créer une ligne
GET    /api/budget-lines/{id}/        # Détail d'une ligne
PUT    /api/budget-lines/{id}/        # Modifier une ligne
DELETE /api/budget-lines/{id}/        # Supprimer une ligne

GET    /api/budget-lines/summary/     # Résumé budgétaire par chantier
```

#### Dépenses
```
GET    /api/expenses/                 # Liste des dépenses
POST   /api/expenses/                 # Enregistrer une dépense
GET    /api/expenses/{id}/            # Détail d'une dépense
PUT    /api/expenses/{id}/            # Modifier une dépense
DELETE /api/expenses/{id}/            # Supprimer une dépense

POST   /api/expenses/{id}/validate_expense/ # Valider une dépense
```

#### Filtres budgétaires
- `?site_id=123` - Filtrer par chantier
- `?category=gros_oeuvre` - Filtrer par catégorie
- `?is_validated=true` - Dépenses validées uniquement

### Resources API

#### Allocations de ressources
```
GET    /api/resource-allocations/     # Liste des allocations
POST   /api/resource-allocations/     # Créer une allocation
GET    /api/resource-allocations/{id}/ # Détail d'une allocation
PUT    /api/resource-allocations/{id}/ # Modifier une allocation
DELETE /api/resource-allocations/{id}/ # Supprimer une allocation

GET    /api/resource-allocations/conflicts/ # Détecter les conflits
```

#### Compositions d'équipes
```
GET    /api/team-compositions/        # Liste des équipes types
POST   /api/team-compositions/        # Créer une équipe type
GET    /api/team-compositions/{id}/   # Détail d'une équipe
PUT    /api/team-compositions/{id}/   # Modifier une équipe
DELETE /api/team-compositions/{id}/   # Supprimer une équipe

POST   /api/team-compositions/{id}/assign_to_site/ # Affecter l'équipe au chantier
```

#### Membres d'équipes
```
GET    /api/team-members/             # Liste des membres d'équipe
POST   /api/team-members/             # Ajouter un membre
PUT    /api/team-members/{id}/        # Modifier un membre
DELETE /api/team-members/{id}/        # Retirer un membre
```

### Journal API

#### Entrées de journal
```
GET    /api/site-log-entries/         # Liste des entrées
POST   /api/site-log-entries/         # Créer une entrée
GET    /api/site-log-entries/{id}/    # Détail d'une entrée
PUT    /api/site-log-entries/{id}/    # Modifier une entrée
DELETE /api/site-log-entries/{id}/    # Supprimer une entrée
```

#### Photos de chantier
```
GET    /api/site-photos/              # Liste des photos
POST   /api/site-photos/              # Ajouter une photo
GET    /api/site-photos/{id}/         # Détail d'une photo
DELETE /api/site-photos/{id}/         # Supprimer une photo
```

#### Documents de chantier
```
GET    /api/site-documents/           # Liste des documents
POST   /api/site-documents/           # Ajouter un document
GET    /api/site-documents/{id}/      # Détail d'un document
PUT    /api/site-documents/{id}/      # Modifier un document
DELETE /api/site-documents/{id}/      # Supprimer un document
```

#### Journal d'activités
```
GET    /api/activity-logs/            # Liste des activités
POST   /api/activity-logs/            # Créer une activité
GET    /api/activity-logs/{id}/       # Détail d'une activité

GET    /api/activity-logs/feed/       # Flux d'activités récentes
```

## Fonctionnalités Transversales

### Filtrage et Recherche
Tous les endpoints supportent :
- **Filtres par champs** : `?field=value`
- **Recherche textuelle** : `?search=terme`
- **Tri** : `?ordering=field` ou `?ordering=-field`
- **Pagination** : `?page=2&page_size=20`

### Actions Personnalisées

#### Sites
- `cockpit/` - Données dashboard pour un chantier
- `dashboard/` - Vue d'ensemble tous chantiers

#### Planning
- `reorder/` - Réorganisation des phases
- `update_progress/` - Mise à jour progression tâche

#### Budget
- `summary/` - Résumé financier par chantier
- `validate_expense/` - Validation de dépense

#### Resources
- `conflicts/` - Détection conflits d'allocation
- `assign_to_site/` - Affectation équipe complète

#### Journal
- `feed/` - Flux d'activités récentes

### Sérialisation

Deux niveaux de sérialisation pour chaque modèle :
- **Liste** : Champs essentiels pour les vues d'ensemble
- **Détail** : Informations complètes avec relations

### Sécurité Multi-Tenant

- **Isolation automatique** : Les données sont isolées par schéma PostgreSQL
- **Pas de filtrage manuel** : django-tenants gère l'isolation
- **Authentification** : Token-based via DRF
- **Permissions** : Contrôle d'accès par rôle utilisateur

## Configuration Technique

### Base de données
```python
DATABASES = {
    'default': {
        'ENGINE': 'django_tenants.postgresql_backend',
        'NAME': 'chantier',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Modèle Tenant
```python
TENANT_MODEL = "core.Client"
TENANT_DOMAIN_MODEL = "core.Domain"
```

### REST Framework
```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}
```

## Exemples d'utilisation

### Créer un chantier
```bash
POST /api/sites/
{
    "name": "Rénovation maison Dupont",
    "description": "Rénovation complète",
    "address": "123 Rue de la Paix, Paris",
    "client_id": "client_123",
    "client_name": "M. Dupont",
    "start_date": "2024-02-01",
    "end_date": "2024-05-31",
    "status": "planned"
}
```

### Obtenir le cockpit d'un chantier
```bash
GET /api/sites/1/cockpit/
```

Réponse :
```json
{
    "site": { ... },
    "kpis": {
        "budget_utilization": 65.5,
        "time_progress": 40.0,
        "task_completion": 35.0,
        "days_remaining": 45
    }
}
```

### Créer une tâche avec dépendance
```bash
POST /api/tasks/
{
    "phase": 1,
    "name": "Coulage béton",
    "description": "Coulage dalle béton RDC",
    "start_date": "2024-02-15",
    "end_date": "2024-02-16",
    "assigned_user": 5,
    "estimated_hours": 16
}

POST /api/task-dependencies/
{
    "predecessor": 2,
    "successor": 3,
    "dependency_type": "finish_to_start",
    "lag_days": 1
}
```

Cette API REST complète permet de supporter tous les user stories définis dans les épics de la documentation, avec une architecture multi-tenant robuste et évolutive.