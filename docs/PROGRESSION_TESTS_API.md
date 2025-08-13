# Progression des Tests API - Chantier Service

## ✅ ÉTAPES TERMINÉES

### 1. Configuration Initiale ✅
- **Problème résolu** : Ajout de `rest_framework` et `django_filters` dans INSTALLED_APPS
- **Problème résolu** : Création du tenant pour localhost
- **Problème résolu** : Configuration des permissions temporaires (`AllowAny`)
- **Problème résolu** : Correction des serializers (champs inexistants supprimés)

### 2. Création de Site ✅
- **Commande testée** : 
```bash
curl --location 'http://localhost:8000/api/sites/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "number": "SITE001",
    "name": "Site de Test",
    "description": "Premier site de test",
    "address": "123 Rue de Test, Paris",
    "client_id": "client-123",
    "status": "planning",
    "planned_start_date": "2025-08-01",
    "planned_end_date": "2025-12-31"
}'
```
- **Résultat** : ✅ Site créé avec succès dans le schema tenant

### 3. Ajout des Méthodes KPI ✅
- **Problème résolu** : Ajout des méthodes manquantes dans le modèle Site :
  - `budget_utilization_percentage` (retourne 0.0 temporairement)
  - `time_progress_percentage` (calcul basé sur les dates)
  - `task_completion_percentage` (utilise overall_progress)
  - `days_remaining` (calcul des jours restants)

---

## ✅ ÉTAPES TERMINÉES (SUITE)

### 4. Tests des Endpoints Sites ✅
- **ID du site créé** : 1
- **Tous les endpoints Sites testés et fonctionnels** ✅
  - GET /api/sites/ ✅
  - GET /api/sites/1/ ✅  
  - GET /api/sites/1/cockpit/ ✅
  - Filtres et recherche ✅

## ✅ ÉTAPES TERMINÉES (SUITE)

### 5. Gestion des Utilisateurs dans les Sites ✅
- **Création d'utilisateurs** ✅
- **Assignment via site-members** ✅
- **Assignment direct dans le site** ✅

## ✅ ÉTAPES TERMINÉES (SUITE)

### 6. Configuration des Endpoints Planning/Tasks ✅
- **Enrichissement des modèles** : Ajout de tous les champs manquants ✅
- **Correction des serializers** : Alignement avec les modèles ✅  
- **Configuration des URLs** : Endpoints planning disponibles ✅
- **Migrations appliquées** : Base de données mise à jour ✅

## 🔄 ÉTAPES EN COURS

### 7. Tests Complets des Endpoints
**ÉTAPE ACTUELLE** : Guide de test pour tous les endpoints

---

## 📋 GUIDE COMPLET DE TEST DES ENDPOINTS

### 🏗️ ENDPOINTS SITES (Testés et Fonctionnels)

#### Endpoints de Base
```bash
# 1. Lister tous les sites
curl --location 'http://localhost:8000/api/sites/'

# 2. Créer un site
curl --location 'http://localhost:8000/api/sites/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "number": "SITE002",
    "name": "Nouveau Site",
    "description": "Description du site",
    "address": "456 Avenue Test, Lyon",
    "client_id": "client-456",
    "status": "planning",
    "planned_start_date": "2025-09-01",
    "planned_end_date": "2026-02-28"
}'

# 3. Détails d'un site
curl --location 'http://localhost:8000/api/sites/1/'

# 4. Modifier un site (PATCH)
curl --location 'http://localhost:8000/api/sites/1/' \
--header 'Content-Type: application/json' \
--request PATCH \
--data '{
    "status": "in_progress",
    "actual_start_date": "2025-07-20"
}'

# 5. Vue cockpit avec KPIs
curl --location 'http://localhost:8000/api/sites/1/cockpit/'
```

#### Filtres et Recherches
```bash
# Recherche par nom
curl --location 'http://localhost:8000/api/sites/?search=Test'

# Filtrage par statut
curl --location 'http://localhost:8000/api/sites/?status=planning'

# Filtrage par client
curl --location 'http://localhost:8000/api/sites/?client_id=client-123'

# Tri par date de création
curl --location 'http://localhost:8000/api/sites/?ordering=-created_at'
```

### 👥 ENDPOINTS SITE-MEMBERS (Testés et Fonctionnels)

```bash
# 1. Lister les membres
curl --location 'http://localhost:8000/api/site-members/'

# 2. Ajouter un membre à un site
curl --location 'http://localhost:8000/api/site-members/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "site": 1,
    "user": 1,
    "role": "Chef de projet",
    "is_active": true,
    "start_date": "2025-07-20"
}'

# 3. Filtrer par site
curl --location 'http://localhost:8000/api/site-members/?site_id=1'
```

---

## 🗓️ ENDPOINTS PLANNING (À Tester Maintenant)

### 📊 ENDPOINTS PHASES

#### Tests de Base
```bash
# 1. Lister toutes les phases
curl --location 'http://localhost:8000/api/phases/'

# 2. Créer une phase
curl --location 'http://localhost:8000/api/phases/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "site": 1,
    "name": "Gros œuvre",
    "description": "Phase de construction du gros œuvre",
    "status": "not_started",
    "order": 1,
    "planned_start_date": "2025-08-01",
    "planned_end_date": "2025-09-30"
}'

# 3. Créer une deuxième phase
curl --location 'http://localhost:8000/api/phases/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "site": 1,
    "name": "Second œuvre",
    "description": "Phase de finitions",
    "status": "not_started",
    "order": 2,
    "planned_start_date": "2025-10-01",
    "planned_end_date": "2025-11-30"
}'

# 4. Détails d'une phase
curl --location 'http://localhost:8000/api/phases/1/'

# 5. Modifier une phase
curl --location 'http://localhost:8000/api/phases/1/' \
--header 'Content-Type: application/json' \
--request PATCH \
--data '{
    "status": "in_progress",
    "progress_percentage": 25.5
}'
```

#### Filtres et Actions Spéciales
```bash
# Filtrer par site
curl --location 'http://localhost:8000/api/phases/?site_id=1'

# Filtrer par statut
curl --location 'http://localhost:8000/api/phases/?status=not_started'

# Réorganiser l'ordre des phases
curl --location 'http://localhost:8000/api/phases/reorder/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "phases": [
        {"id": 2, "order": 1},
        {"id": 1, "order": 2}
    ]
}'
```

### ✅ ENDPOINTS TASKS

#### Tests de Base
```bash
# 1. Lister toutes les tâches
curl --location 'http://localhost:8000/api/tasks/'

# 2. Créer une tâche
curl --location 'http://localhost:8000/api/tasks/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "phase": 1,
    "name": "Fondations",
    "description": "Coulage des fondations",
    "status": "not_started",
    "priority": "high",
    "assigned_user": 1,
    "planned_start_date": "2025-08-01",
    "planned_end_date": "2025-08-05",
    "estimated_duration_days": 5,
    "estimated_hours": 40,
    "notes": "Prévoir béton spécial"
}'

# 3. Créer une deuxième tâche
curl --location 'http://localhost:8000/api/tasks/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "phase": 1,
    "name": "Élévation murs",
    "description": "Construction des murs porteurs",
    "status": "not_started",
    "priority": "medium",
    "assigned_user": 2,
    "planned_start_date": "2025-08-06",
    "planned_end_date": "2025-08-15",
    "estimated_duration_days": 10,
    "estimated_hours": 80
}'

# 4. Détails d'une tâche
curl --location 'http://localhost:8000/api/tasks/1/'

# 5. Mettre à jour le progrès d'une tâche
curl --location 'http://localhost:8000/api/tasks/1/update_progress/' \
--header 'Content-Type: application/json' \
--request PATCH \
--data '{
    "progress_percentage": 50
}'
```

#### Filtres et Recherches
```bash
# Filtrer par phase
curl --location 'http://localhost:8000/api/tasks/?phase_id=1'

# Filtrer par site
curl --location 'http://localhost:8000/api/tasks/?site_id=1'

# Filtrer par statut
curl --location 'http://localhost:8000/api/tasks/?status=not_started'

# Filtrer par priorité
curl --location 'http://localhost:8000/api/tasks/?priority=high'

# Filtrer par utilisateur assigné
curl --location 'http://localhost:8000/api/tasks/?assigned_user=1'

# Recherche dans le nom/description
curl --location 'http://localhost:8000/api/tasks/?search=fondations'

# Tri par priorité
curl --location 'http://localhost:8000/api/tasks/?ordering=priority'
```

### 🔗 ENDPOINTS TASK-DEPENDENCIES

#### 📖 Comprendre les Dépendances de Tâches

Les dépendances définissent l'**ordre d'exécution** des tâches. Une dépendance indique qu'une tâche ne peut **pas commencer** avant qu'une autre soit **terminée**.

**Concepts clés :**
- **Predecessor (Prédécesseur)** : La tâche qui doit finir EN PREMIER
- **Successor (Successeur)** : La tâche qui doit attendre
- **Dependency Type** : Type de relation (finish_to_start = finir-avant-commencer)
- **Lag Days** : Délai supplémentaire en jours après la fin du prédécesseur

#### 🏗️ Exemple Concret de Construction

Supposons ces tâches dans l'ordre logique :
1. **Tâche ID 1** : "Fondations" (doit finir en premier)
2. **Tâche ID 2** : "Élévation murs" (ne peut commencer qu'après les fondations)
3. **Tâche ID 3** : "Toiture" (ne peut commencer qu'après les murs)
4. **Tâche ID 4** : "Électricité" (peut commencer après les murs, en parallèle de la toiture)

#### 📋 Tests des Dépendances

```bash
# 1. Lister toutes les dépendances (vide au début)
curl --location 'http://localhost:8000/api/task-dependencies/'

# 2. Créer la première dépendance : Fondations → Élévation murs
curl --location 'http://localhost:8000/api/task-dependencies/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "predecessor": 1,
    "successor": 2,
    "dependency_type": "finish_to_start",
    "lag_days": 0
}'

# 3. Créer la deuxième dépendance : Élévation murs → Toiture
curl --location 'http://localhost:8000/api/task-dependencies/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "predecessor": 2,
    "successor": 3,
    "dependency_type": "finish_to_start",
    "lag_days": 1
}'

# 4. Créer une dépendance avec délai : Élévation murs → Électricité (2 jours d'attente)
curl --location 'http://localhost:8000/api/task-dependencies/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "predecessor": 2,
    "successor": 4,
    "dependency_type": "finish_to_start",
    "lag_days": 2
}'

# 5. Voir toutes les dépendances créées
curl --location 'http://localhost:8000/api/task-dependencies/'

# 6. Filtrer les dépendances d'un site spécifique
curl --location 'http://localhost:8000/api/task-dependencies/?site_id=1'
```

#### ⚠️ Gestion des Erreurs

```bash
# Test 1: Tentative de dépendance circulaire (DOIT ÉCHOUER)
# Si vous essayez : Tâche 3 → Tâche 1 alors que 1 → 2 → 3 existe déjà
curl --location 'http://localhost:8000/api/task-dependencies/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "predecessor": 3,
    "successor": 1,
    "dependency_type": "finish_to_start",
    "lag_days": 0
}'

# Test 2: Auto-dépendance (DOIT ÉCHOUER)
# Une tâche ne peut pas dépendre d'elle-même
curl --location 'http://localhost:8000/api/task-dependencies/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "predecessor": 1,
    "successor": 1,
    "dependency_type": "finish_to_start",
    "lag_days": 0
}'
```

#### 🔍 Interprétation des Résultats

Quand vous listez les dépendances, vous devriez voir :
```json
{
    "results": [
        {
            "id": 1,
            "predecessor": 1,
            "successor": 2,
            "predecessor_name": "Fondations",
            "successor_name": "Élévation murs",
            "dependency_type": "finish_to_start",
            "lag_days": 0
        }
    ]
}
```

**Cela signifie :** 
- La tâche "Élévation murs" ne peut pas commencer tant que "Fondations" n'est pas terminée
- Aucun délai supplémentaire (lag_days = 0)

#### 🎯 Types de Dépendances Supportés

- **"finish_to_start"** : Le successeur commence quand le prédécesseur finit (le plus courant)
- **Autres types** peuvent être ajoutés plus tard (start_to_start, finish_to_finish, etc.)

#### 💡 Cas d'Usage Réels

1. **Séquence obligatoire** : Fondations → Murs → Toiture
2. **Délai de séchage** : Coulage béton → Attendre 7 jours → Décoffrage
3. **Dépendances multiples** : Murs ET Électricité → Cloisons sèches
4. **Travaux parallèles** : Après murs, on peut faire Toiture ET Plomberie en même temps

---

## 🎯 ORDRE DE TEST RECOMMANDÉ

### Étape 1 : Phases (Faites en premier)
1. Créer 2-3 phases pour le site existant
2. Tester les filtres par site
3. Tester la modification de statut

### Étape 2 : Tâches
1. Créer 3-4 tâches dans les phases
2. Assigner des utilisateurs différents
3. Tester tous les filtres
4. Tester la mise à jour de progrès

### Étape 3 : Dépendances
1. Créer des liens entre les tâches
2. Vérifier la logique de dépendances

---

## ⚠️ POINTS À VÉRIFIER

1. **Cohérence des données** : Les KPIs du cockpit se mettent-ils à jour ?
2. **Filtres multi-critères** : Combiner plusieurs filtres
3. **Validation des dates** : Tester des dates invalides
4. **Gestion des erreurs** : Tenter de créer des dépendances circulaires

---

## 🚀 PROCHAINES ÉTAPES APRÈS PLANNING

Une fois Planning testé, nous configurerons :
1. **Budget API** (`/api/budget-lines/`, `/api/expenses/`)
2. **Resources API** (`/api/resource-allocations/`)
3. **Journal API** (`/api/journal-entries/`)

---

### 5. Test de l'Endpoint Cockpit (En attente de l'ID)
```bash
curl --location 'http://localhost:8000/api/sites/[ID]/cockpit/'
```
**Résultat attendu** : Vue cockpit avec KPIs calculés

### 6. Tests des Filtres et Recherche
```bash
# Recherche par nom
curl --location 'http://localhost:8000/api/sites/?search=Test'

# Filtrage par statut
curl --location 'http://localhost:8000/api/sites/?status=planning'

# Filtrage par client
curl --location 'http://localhost:8000/api/sites/?client_id=client-123'

# Tri par date
curl --location 'http://localhost:8000/api/sites/?ordering=-created_at'
```

### 7. Tests des Site-Members
```bash
# Liste des membres
curl --location 'http://localhost:8000/api/site-members/'

# Création d'un membre (nécessite un utilisateur existant)
curl --location 'http://localhost:8000/api/site-members/' \
--header 'Content-Type: application/json' \
--request POST \
--data '{
    "site": [ID_DU_SITE],
    "user": [ID_UTILISATEUR],
    "role": "Chef de chantier",
    "is_active": true,
    "start_date": "2025-07-20"
}'
```

### 8. Tests CRUD Complets
- **GET** site spécifique : `/api/sites/[ID]/`
- **PUT** mise à jour complète : `/api/sites/[ID]/`
- **PATCH** mise à jour partielle : `/api/sites/[ID]/`
- **DELETE** suppression : `/api/sites/[ID]/`

---

## 🎯 OBJECTIF IMMÉDIAT

**Vous devez maintenant exécuter :**
```bash
curl --location 'http://localhost:8000/api/sites/'
```

**Et me dire quel est l'ID du site dans la réponse JSON.**

---

## 📊 RÉCAPITULATIF DES ENDPOINTS FONCTIONNELS

### Sites API
- ✅ `POST /api/sites/` - Créer un site
- ⏳ `GET /api/sites/` - Lister les sites (en cours de test)
- ⏳ `GET /api/sites/[ID]/` - Détails d'un site (en attente)
- ⏳ `GET /api/sites/[ID]/cockpit/` - Vue cockpit (en attente)
- ⏳ `PUT/PATCH /api/sites/[ID]/` - Modifier un site (en attente)
- ⏳ `DELETE /api/sites/[ID]/` - Supprimer un site (en attente)

### Site-Members API
- ⏳ `GET /api/site-members/` - Lister les membres (à tester)
- ⏳ `POST /api/site-members/` - Ajouter un membre (à tester)

---

## ⚠️ NOTES IMPORTANTES

1. **Authentification** : Actuellement en mode `AllowAny` pour les tests
2. **Multi-tenant** : Fonctionne correctement (tenant UUID visible dans les logs)
3. **Planning/Tasks** : Endpoints pas encore configurés (sera la prochaine étape après Sites)

---

## 🚀 APRÈS LES TESTS SITES

Une fois les tests Sites terminés, nous configurerons :
1. Les endpoints Planning/Tasks (`/api/phases/`, `/api/tasks/`)
2. Les endpoints Budget (`/api/budget-lines/`, `/api/expenses/`)
3. Les endpoints Resources (`/api/resource-allocations/`)
4. Les endpoints Journal (`/api/journal-entries/`)