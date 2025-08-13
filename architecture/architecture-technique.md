# Architecture Technique : Module de Gestion de Chantier (`chantier-service`)

## 1. Vue d'Ensemble et Principes Clés

Ce document décrit l'architecture technique du service de gestion de chantier, un projet Django conçu pour être robuste, évolutif et sécurisé.

- **Framework Principal** : **Django 5.x** avec **Django Rest Framework (DRF)** pour l'exposition des API.
- **Base de Données** : PostgreSQL, pour sa robustesse et son support natif des fonctionnalités avancées requises par la gestion multi-tenant.
- **Principe Fondamental** : Le service est conçu comme un microservice autonome (`chantier-service`) qui s'intègre dans un écosystème de services existants.

## 2. Architecture Multi-Tenant

Pour garantir une isolation stricte des données entre les différentes entreprises clientes, une approche **multi-tenant basée sur les schémas PostgreSQL** sera implémentée.

- **Bibliothèque Recommandée** : `django-tenants`.
- **Fonctionnement** :
  - Un schéma `public` contiendra les modèles partagés, notamment le modèle `Tenant` (entreprise cliente) qui est géré par le `tenant-service`.
  - Chaque tenant (entreprise) possédera son propre schéma de base de données (`tenant_1`, `tenant_2`, etc.).
  - Toutes les données spécifiques à un chantier (tâches, budgets, etc.) seront stockées dans le schéma du tenant correspondant.
- **Routage** : `django-tenants` identifiera le tenant actif via le nom de domaine ou un sous-domaine dans la requête HTTP (ex: `entreprise-a.beenaya.app/chantiers`) et ajustera automatiquement le `search_path` de PostgreSQL pour pointer vers le bon schéma.

## 3. Structure du Projet : Applications Django (`startups`)

Le projet sera découpé en plusieurs applications Django pour assurer une séparation claire des responsabilités, en s'alignant sur les épopées définies dans le backlog.

1.  **`core`**
    - **Responsabilité** : Contient la logique transversale, les modèles de base abstraits (ex: `TimeStampedModel`), les permissions personnalisées, et les configurations globales du projet.

2.  **`sites`** (ou `chantiers`)
    - **Responsabilité** : Gère le modèle principal `Site` (Chantier). Centralise les informations de base, le statut, et le cockpit du chantier (Épopée 1).
    - **Modèles clés** : `Site`, `SiteMember`.

3.  **`planning`**
    - **Responsabilité** : Gère toute la logique de planification : phases, tâches, dépendances et visualisation (Épopée 2).
    - **Modèles clés** : `Phase`, `Task`, `TaskDependency`.

4.  **`budget`**
    - **Responsabilité** : Gère le suivi financier. Contient les lignes budgétaires (issues des devis), l'imputation des dépenses et le calcul de la marge (Épopée 3).
    - **Modèles clés** : `BudgetLine`, `Expense`.

5.  **`resources`**
    - **Responsabilité** : Gère l'affectation des ressources humaines et matérielles aux chantiers et aux tâches (Épopée 4).
    - **Modèles clés** : `ResourceAllocation`.

6.  **`journal`**
    - **Responsabilité** : Gère le journal de chantier, y compris les entrées textuelles, les photos, et la génération de rapports (Épopée 5).
    - **Modèles clés** : `SiteLogEntry`.

## 4. Interfaces API (Endpoints)

Le `chantier-service` exposera des endpoints RESTful et interagira avec les autres services de la plateforme.

### 4.1. Endpoints Exposés par `chantier-service`

Ces endpoints seront utilisés par le frontend et les autres services pour interagir avec le module de chantier.

- **Gestion des Chantiers :**
  - `GET /sites/` : Lister tous les chantiers (avec filtres).
  - `POST /sites/` : Créer un chantier manuellement.
  - `POST /sites/from-opportunity/` : Créer un chantier à partir d'une opportunité.
  - `GET /sites/{site_id}/` : Obtenir les détails d'un chantier (le "cockpit").
  - `PATCH /sites/{site_id}/` : Mettre à jour un chantier.

- **Gestion de la Planification :**
  - `GET /sites/{site_id}/phases/` : Lister les phases d'un chantier.
  - `POST /sites/{site_id}/phases/` : Ajouter une phase.
  - `GET /tasks/` : Lister les tâches (avec filtres par chantier, phase, etc.).
  - `POST /tasks/` : Ajouter une tâche à une phase.
  - `GET /tasks/{task_id}/` : Détails d'une tâche.
  - `PATCH /tasks/{task_id}/` : Mettre à jour une tâche (ex: avancement).

- **Gestion du Budget :**
  - `GET /sites/{site_id}/budget-lines/` : Lister les lignes budgétaires d'un chantier.
  - `GET /sites/{site_id}/expenses/` : Lister les dépenses d'un chantier.
  - `POST /sites/{site_id}/expenses/` : **Endpoint clé pour les intégrations.** Permet d'imputer une dépense (manuelle, ou poussée par `stock-service` ou un futur `planning-service`).

- **Gestion des Ressources :**
  - `GET /sites/{site_id}/allocations/` : Lister les affectations de ressources pour un chantier.
  - `POST /allocations/` : Affecter une ressource (personnel, matériel) à une tâche.

### 4.2. Intégrations avec les Services Externes

Le `chantier-service` consommera les API des services suivants pour fonctionner.

- **`tenant-service`**
  - **Usage** : Valider l'existence du tenant lors d'une requête.
  - **Endpoint (Exemple)** : `GET /tenants/{tenant_id}/`

- **`authentification-service`**
  - **Usage** : Récupérer les détails des utilisateurs pour les affectations (Conducteur de travaux, Chef de chantier).
  - **Endpoint (Exemple)** : `GET /users/{user_id}/`

- **`tiers-service`**
  - **Usage** : Récupérer la liste des clients pour la création de chantier et des sous-traitants pour l'affectation aux tâches.
  - **Endpoint (Exemple)** : `GET /tiers/?type=client` ou `GET /tiers/?type=subcontractor`

- **`opportunite-service`**
  - **Usage** : Récupérer les détails d'une opportunité acceptée pour pré-remplir un nouveau chantier, y compris les lignes de budget.
  - **Endpoint (Exemple)** : `GET /opportunities/{opportunity_id}/`

- **`gestion-materiel-service`**
  - **Usage** : Consulter la disponibilité du matériel et le réserver pour un chantier.
  - **Endpoint (Exemple)** : `GET /materials/{material_id}/availability?start_date=...&end_date=...`

- **`gestion-stock-service`**
  - **Usage** : (Passif) Reçoit des notifications de sortie de stock via le endpoint `POST /sites/{site_id}/expenses/`.

- **`facturation-service`**
  - **Usage** : Envoyer des propositions de factures (situations de travaux) et récupérer leur statut.
  - **Endpoint (Exemple)** : `POST /invoices/` et `GET /invoices/{invoice_id}/status`

- **`ged-service`** (Gestion Électronique des Documents)
  - **Usage** : Stocker et récupérer les documents et photos liés à un chantier ou à une tâche.
  - **Endpoint (Exemple)** : `POST /documents/` et `GET /documents/{document_id}/`
