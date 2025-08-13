### **Plan du Document : User Stories Détaillées du Module de Gestion de Chantier**

**1. Introduction**
    *   Objectif des User Stories
    *   Format "As a... I want to... So that..."
    *   Rappel des Personas clés

**2. Épopées (Epics) et User Stories Associées**

    **Épopée 1 : Création et Vue d'Ensemble du Chantier**
        *   US 1.1 : Créer un Chantier Manuellement
        *   US 1.2 : Créer un Chantier depuis une Opportunité Acceptée
        *   US 1.3 : Visualiser la Liste des Chantiers
        *   US 1.4 : Consulter les Détails d'un Chantier (le "Cockpit")

    **Épopée 2 : Planification du Travail (Phases, Tâches, Dépendances)**
        *   US 2.1 : Décomposer le Chantier en Phases
        *   US 2.2 : Définir les Tâches au sein des Phases
        *   US 2.3 : Gérer les Dépendances entre les Tâches
        *   US 2.4 : Visualiser le Planning (Diagramme de Gantt Simple)
        *   US 2.5 : Recaler le Planning en cas de Retard

    **Épopée 3 : Suivi Budgétaire et Imputation des Dépenses**
        *   US 3.1 : Visualiser le Budget Initial du Chantier
        *   US 3.2 : Imputer une Dépense Manuellement
        *   US 3.3 : Imputer Automatiquement les Coûts de Main d'Œuvre (Intégration Planning)
        *   US 3.4 : Imputer Automatiquement les Coûts de Matériaux (Intégration Stock)
        *   US 3.5 : Consulter la Marge et les Écarts Budgétaires

    **Épopée 4 : Gestion et Affectation des Ressources**
        *   US 4.1 : Affecter du Personnel à un Chantier/Tâche
        *   US 4.2 : Affecter du Matériel à un Chantier/Tâche
        *   US 4.3 : Gérer les Sous-Traitants sur une Tâche
        *   US 4.4 : Consulter la Disponibilité des Ressources

    **Épopée 5 : Suivi d'Avancement et Reporting Terrain**
        *   US 5.1 : Mettre à Jour l'Avancement d'une Tâche (Via Mobile)
        *   US 5.2 : Enregistrer une Entrée dans le Journal de Chantier
        *   US 5.3 : Ajouter des Photos au Journal de Chantier
        *   US 5.4 : Générer un Rapport de Chantier (PDF)

    **Épopée 6 : Facturation à l'Avancement**
        *   US 6.1 : Visualiser l'Avancement Facturable
        *   US 6.2 : Générer une Proposition de Situation de Travaux
        *   US 6.3 : Suivre le Statut de la Proposition de Facture

    **Épopée 7 : Gestion Documentaire et Communication**
        *   US 7.1 : Lier des Documents au Chantier/Tâche
        *   US 7.2 : Consulter les Documents Liés
        *   US 7.3 : Visualiser le Fil d'Activité Général du Chantier

**3. Dépendances et Hypothèses**

---

Commençons maintenant avec la première partie !

---

### **User Stories Détaillées : Module de Gestion de Chantier**

#### **1. Introduction**

Ce document présente les fonctionnalités du Module de Gestion de Chantier sous forme de "User Stories". Une User Story est une description courte et simple d'une fonctionnalité vue du point de vue de l'utilisateur. Son format standard est : "En tant que [rôle utilisateur], je veux [action/fonctionnalité], afin que [bénéfice/valeur]."

Ce format nous aide à rester centrés sur la valeur pour l'utilisateur. Chaque User Story est accompagnée de ses critères d'acceptation, qui définissent précisément quand la fonctionnalité est considérée comme "terminée" et réussie.

**Rappel des Personas Clés :**
*   **Gérant :** Le dirigeant de la PME, focus sur la rentabilité et la vue d'ensemble.
*   **Conducteur de Travaux :** Responsable de la planification, du suivi budgétaire et de la coordination.
*   **Chef de Chantier :** Responsable des opérations quotidiennes sur le terrain, focus sur la saisie et la consultation mobile.
*   **Administratif :** Responsable des tâches de bureau, y compris la facturation et la documentation.

---

#### **2. Épopées (Epics) et User Stories Associées**

---

##### **Épopée 1 : Création et Vue d'Ensemble du Chantier**
Cette épopée couvre les fonctionnalités permettant d'initier un nouveau chantier dans Beenaya et d'accéder à ses informations de base et à une vue synthétique.

**US 1.1 : Créer un Chantier Manuellement**
*   **En tant que** Gérant ou Conducteur de Travaux,
*   **Je veux** pouvoir créer un nouveau chantier manuellement,
*   **Afin que** je puisse suivre des projets qui n'ont pas forcément été générés par un devis dans Beenaya ou dont je n'ai pas le devis.

*   **Description :** Fournit un formulaire pour saisir les informations de base d'un chantier qui ne provient pas d'un devis Beenaya.
*   **Critères d'Acceptation :**
    *   Un bouton "Ajouter un Chantier" est visible depuis la liste des chantiers.
    *   Le formulaire de création demande au minimum le nom du chantier, le client (sélectionné dans le `tiers-service`), et les dates de début et de fin prévues.
    *   L'adresse du chantier peut être saisie manuellement ou sélectionnée depuis les adresses du client.
    *   Un numéro de chantier unique est généré automatiquement ou peut être spécifié si autorisé (`Module 2`).
    *   Le statut par défaut est "Planification".
    *   Le chantier créé est visible dans la liste des chantiers.

**US 1.2 : Créer un Chantier depuis une Opportunité Acceptée**
*   **En tant que** Gérant ou Conducteur de Travaux,
*   **Je veux** pouvoir créer un nouveau chantier directement depuis une opportunité qui a été "Acceptée",
*   **Afin que** les informations de l'opportunité (client, adresse, lignes de prestations, budget prévisionnel) soient automatiquement pré-remplies et liées au chantier, me faisant gagner du temps et assurant la cohérence des données.

*   **Description :** Déclenche la création d'un chantier en se basant sur une opportunité existante dans le `opportunite-service`.
*   **Critères d'Acceptation :**
    *   Sur la fiche d'une opportunité dont le statut est "Acceptée", un bouton "Créer un Chantier" est visible.
    *   En cliquant, un formulaire de création de chantier s'ouvre, pré-rempli avec :
        *   Nom du chantier (ex: "Chantier - Objet de l'opportunité").
        *   Client et son adresse (depuis l'opportunité).
        *   Dates prévisionnelles (date de l'acceptation comme début, durée estimée à définir ou laisser vide).
        *   Le champ `source_opportunity_id` est automatiquement renseigné avec l'ID de l'opportunité.
    *   Les lignes de prestations de l'opportunité sont automatiquement importées et créent les `BudgetLine` associées au chantier (avec leurs coûts prévisionnels - déboursé sec et prix de vente).
    *   Le statut du chantier est "Planification" par défaut.
    *   L'opportunité est marquée comme "Transformée en Chantier" ou un lien bidirectionnel est établi.

**US 1.3 : Visualiser la Liste des Chantiers**
*   **En tant que** Gérant, Conducteur de Travaux ou Administratif,
*   **Je veux** pouvoir visualiser une liste de tous les chantiers de l'entreprise,
*   **Afin de** rapidement obtenir une vue d'ensemble de l'activité, identifier les projets clés et naviguer vers les détails.

*   **Description :** Affiche un tableau récapitulatif de tous les chantiers avec des filtres et options de recherche.
*   **Critères d'Acceptation :**
    *   Un tableau affiche les colonnes suivantes : Nom du Chantier, Numéro, Client, Statut (avec pastille couleur), Dates Prévues (début/fin), % Avancement Global, Marge Estimée (pour Gérant/Conducteur de Travaux).
    *   Le tableau est paginé (ex: 20 par page).
    *   Une barre de recherche permet de filtrer par nom de chantier, numéro ou nom du client.
    *   Des filtres rapides par statut sont disponibles (ex: "En cours", "Terminés", "En planification").
    *   Le nom de chaque chantier dans le tableau est un lien cliquable vers sa fiche détaillée.

**US 1.4 : Consulter les Détails d'un Chantier (le "Cockpit")**
*   **En tant que** Gérant, Conducteur de Travaux, Chef de Chantier ou Administratif,
*   **Je veux** pouvoir accéder à une page détaillée pour chaque chantier,
*   **Afin de** centraliser toutes les informations pertinentes, piloter sa performance et coordonner les actions de manière efficace.

*   **Description :** La page d'accueil de chaque chantier, un "cockpit" visuel et informatif.
*   **Critères d'Acceptation :**
    *   La page affiche clairement le Nom du Chantier et son Numéro.
    *   **Section KPIs (Pilotage) :**
        *   Une jauge visuelle "Marge Brute Actuelle" (calculée sur (Total Facturé - Coût Réel) / Total Facturé). La couleur de la jauge change selon des seuils (Vert, Orange, Rouge).
        *   Une barre de progression "Consommation Budget" (Coût Réel Total / Coût Prévu Total).
        *   Une barre de progression "Avancement vs. Temps Écoulé" (comparaison visuelle des pourcentages).
        *   Des indicateurs numériques pour le Total Prévu, Total Réalisé, Total Facturé, Reste à Facturer, Reste à Dépenser.
    *   **Section Informations Générales :** Récapitulatif du statut, client, adresse, dates, responsables (Conducteur de Travaux, Chef de Chantier avec lien vers leur fiche `user-service`).
    *   **Section "Fil d'Activité Récent" (Coordination) :** Les 5-10 dernières entrées importantes du journal de chantier, photos ajoutées, dépenses imputées, événements.
    *   **Navigation :** Des onglets ou un menu latéral permettent de naviguer vers les sections détaillées du chantier (Planification, Budget, Journal, Documents, Affectations).
Parfait, voici la suite du document "User Stories Détaillées du Module de Gestion de Chantier", enchaînons avec l'Épopée 2.

---

### **User Stories Détaillées : Module de Gestion de Chantier (Suite)**

#### **2. Épopées (Epics) et User Stories Associées (Suite)**

---

##### **Épopée 2 : Planification du Travail (Phases, Tâches, Dépendances)**
Cette épopée se concentre sur l'**Ordonnancement** détaillé du travail, permettant aux utilisateurs de structurer, séquencer et visualiser le déroulement d'un chantier.

**US 2.1 : Décomposer le Chantier en Phases**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir décomposer mon chantier en grandes phases (ex: "Gros Œuvre", "Second Œuvre", "Finitions"),
*   **Afin de** structurer le travail de manière logique et d'organiser ma planification à un haut niveau.

*   **Description :** Permet la création, la modification et la réorganisation des phases d'un chantier.
*   **Critères d'Acceptation :**
    *   Sur la fiche détaillée du chantier, un onglet "Planification" ou "Planning" est disponible.
    *   Dans cette section, je peux voir une liste des phases existantes.
    *   Un bouton "+ Ajouter une Phase" est présent.
    *   Pour chaque phase, je peux saisir un nom et des dates de début/fin prévues.
    *   Je peux réordonner les phases par glisser-déposer ou via des boutons haut/bas.
    *   Je peux renommer ou supprimer une phase (sous réserve qu'aucune tâche ne lui soit liée, ou avec un avertissement de suppression en cascade).

**US 2.2 : Définir les Tâches au sein des Phases**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir créer des tâches spécifiques et concrètes au sein de chaque phase,
*   **Afin de** détailler le travail à accomplir et d'assigner des ressources précises.

*   **Description :** Permet la création, la modification et la suppression de tâches.
*   **Critères d'Acceptation :**
    *   Sous chaque phase, je peux voir une liste des tâches qui lui sont rattachées.
    *   Un bouton "+ Ajouter une Tâche" est présent sous chaque phase ou un mécanisme pour ajouter des lignes de tâches.
    *   Pour chaque tâche, je peux saisir :
        *   Un nom/description (ex: "Coulage des fondations", "Pose des fenêtres").
        *   Des dates de début et de fin prévues.
        *   Une durée estimée (calculée automatiquement si dates saisies, ou saisie manuelle).
        *   Lier la tâche à une ou plusieurs lignes de budget (pour la traçabilité des coûts).
        *   Associer un sous-traitant (sélection depuis `tiers-service`).
    *   Je peux modifier ou supprimer une tâche existante.

**US 2.3 : Gérer les Dépendances entre les Tâches**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir définir des relations de dépendance "Fin-à-Début" entre les tâches,
*   **Afin de** m'assurer que les travaux sont planifiés dans le bon ordre logique et d'éviter les erreurs de séquençage.

*   **Description :** Permet de créer un lien où une tâche ne peut commencer qu'après la fin d'une autre.
*   **Critères d'Acceptation :**
    *   Dans la vue de planification (Gantt ou tableau), je peux sélectionner une tâche et la désigner comme "prédécesseur" ou "successeur" d'une autre.
    *   Une fois une dépendance établie, la date de début du successeur ne peut pas être antérieure à la date de fin du prédécesseur. Si je tente de le faire, un avertissement ou un blocage se produit.
    *   La visualisation du planning (Gantt) affiche clairement ces dépendances (par des flèches par exemple).
    *   Je peux supprimer une dépendance existante.

**US 2.4 : Visualiser le Planning (Diagramme de Gantt Simple)**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir visualiser mon planning sous forme de diagramme de Gantt,
*   **Afin de** comprendre rapidement la chronologie des tâches, les chevauchements et l'impact des dépendances.

*   **Description :** Offre une représentation graphique simple du planning du chantier.
*   **Critères d'Acceptation :**
    *   Une vue "Gantt" est disponible dans l'onglet "Planification" du chantier.
    *   Les phases et les tâches y sont affichées comme des barres sur une échelle de temps (jours/semaines).
    *   La longueur des barres représente la durée des tâches/phases.
    *   Les dépendances "Fin-à-Début" sont visuellement représentées (flèches).
    *   Les tâches/phases peuvent être colorées différemment selon leur statut (non commencé, en cours, terminé, en retard).
    *   Les dates clés du chantier sont affichées (début prévu, fin prévue).

**US 2.5 : Recaler le Planning en cas de Retard**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** être alerté si une tâche prend du retard et avoir la possibilité de recalibrer automatiquement les tâches suivantes,
*   **Afin de** minimiser l'impact d'un retard et de maintenir mon planning à jour de manière efficace.

*   **Description :** Le système détecte les retards et propose une action corrective.
*   **Critères d'Acceptation :**
    *   Si la date de fin réelle d'une tâche dépassée sa date de fin prévue, ou si son avancement est significativement en dessous de la progression attendue à une date donnée, la tâche est visuellement signalée comme "en retard".
    *   Si des tâches dépendantes de cette tâche en retard existent, un bouton ou une notification "Recaler le planning" apparaît.
    *   En cliquant sur ce bouton, le système propose de décaler automatiquement les dates de début des tâches dépendantes pour tenir compte du retard.
    *   Je dois pouvoir prévisualiser les changements avant de les appliquer et confirmer le recalage.
    *   Une fois le recalage confirmé, les nouvelles dates sont enregistrées et le planning est mis à jour.

---

Suite du document des User Stories détaillées.

---

### **User Stories Détaillées : Module de Gestion de Chantier (Suite)**

#### **2. Épopées (Epics) et User Stories Associées (Suite)**

---

##### **Épopée 3 : Suivi Budgétaire et Imputation des Dépenses**
Cette épopée concerne le **Pilotage** financier du chantier, permettant de suivre la rentabilité et de contrôler les coûts.

**US 3.1 : Visualiser le Budget Initial du Chantier**
*   **En tant que** Gérant ou Conducteur de Travaux,
*   **Je veux** pouvoir visualiser le budget initial de mon chantier, tel qu'importé du devis,
*   **Afin de** comprendre la base financière du projet et les objectifs de coût et de vente par poste.

*   **Description :** Affiche une vue détaillée du budget prévisionnel.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Budget" du chantier, une section "Budget Prévisionnel" est visible.
    *   Cette section liste toutes les `BudgetLine` importées, affichant pour chacune :
        *   La description de la prestation.
        *   Le `Déboursé Sec Unitaire` (coût unitaire prévu).
        *   La `Quantité Estimée` (si applicable).
        *   Le `Déboursé Sec Total` (coût total prévu pour cette ligne).
        *   Le `Prix de Vente Total Prévu`.
    *   Les totaux du `Déboursé Sec Global` et du `Prix de Vente Global` sont affichés en haut de la section.

**US 3.2 : Imputer une Dépense Manuellement**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir saisir manuellement une dépense pour un chantier et l'imputer à une ligne budgétaire spécifique,
*   **Afin de** suivre des coûts non couverts par des intégrations automatiques (ex: petit achat, note de frais, imprévu) et maintenir mon budget à jour.

*   **Description :** Permet d'ajouter une `Expense` sur une `BudgetLine`.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Budget" du chantier, un bouton "+ Ajouter une Dépense" est disponible.
    *   Un formulaire apparaît, me demandant :
        *   Le type de dépense (liste déroulante : "Main d'œuvre", "Fourniture", "Sous-traitance", "Autre").
        *   Le montant de la dépense.
        *   Une description détaillée.
        *   La date de la dépense.
        *   La `BudgetLine` à laquelle imputer cette dépense (liste de recherche).
    *   Une fois la dépense enregistrée, le "Coût Réel" de la `BudgetLine` concernée et du chantier global est mis à jour.
    *   La dépense apparaît dans le "Fil d'Activité Récent" du chantier.

**US 3.3 : Imputer Automatiquement les Coûts de Main d'Œuvre (Intégration Planning)**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** que les heures de travail validées pour mon personnel soient automatiquement converties en coûts et imputées aux bonnes lignes budgétaires de mon chantier,
*   **Afin de** ne pas avoir à saisir manuellement ces coûts et de disposer d'un suivi précis et en temps réel de mes dépenses de main d'œuvre.

*   **Description :** Le `planning-service` pousse les coûts de main d'œuvre vers le `chantier-service`.
*   **Critères d'Acceptation :**
    *   Lorsqu'une feuille de temps ou une affectation de personnel sur une tâche d'un chantier est validée dans le `planning-service`, le coût horaire associé à l'employé est multiplié par le nombre d'heures.
    *   Ce coût est ensuite automatiquement envoyé (`POST /sites/{site_id}/expenses/`) au `chantier-service` avec le `type: LABOR`, une description et le `budget_line_id` concerné (si l'affectation est liée à une tâche elle-même liée à une ligne budgétaire).
    *   La dépense apparaît dans la liste des "Dépenses Réelles" du budget du chantier et dans son "Fil d'Activité Récent".
    *   Le "Coût Réel" de la `BudgetLine` et du chantier est automatiquement mis à jour.

**US 3.4 : Imputer Automatiquement les Coûts de Matériaux (Intégration Stock)**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** que les matériaux qui sortent de mon stock pour un chantier soient automatiquement valorisés en coûts et imputés aux bonnes lignes budgétaires,
*   **Afin de** suivre précisément les dépenses de matériaux sans saisie manuelle et avoir une vue à jour de mon budget.

*   **Description :** Le `stock-service` pousse les coûts des matériaux consommés vers le `chantier-service`.
*   **Critères d'Acceptation :**
    *   Lorsqu'une sortie de stock est enregistrée dans le `stock-service` et qu'elle est affectée à un chantier (via un bon de sortie ou une demande d'approvisionnement), la valeur des matériaux sortis est calculée (quantité * prix d'achat).
    *   Ce coût est ensuite automatiquement envoyé (`POST /sites/{site_id}/expenses/`) au `chantier-service` avec le `type: SUPPLY`, une description et le `budget_line_id` concerné (si la sortie est liée à une tâche ou un besoin précis).
    *   La dépense apparaît dans la liste des "Dépenses Réelles" du budget du chantier et dans son "Fil d'Activité Récent".
    *   Le "Coût Réel" de la `BudgetLine` et du chantier est automatiquement mis à jour.

**US 3.5 : Consulter la Marge et les Écarts Budgétaires**
*   **En tant que** Gérant ou Conducteur de Travaux,
*   **Je veux** pouvoir consulter à tout moment la marge brute actuelle de mon chantier et les écarts par rapport au budget prévisionnel,
*   **Afin de** piloter la rentabilité, identifier les postes de dépenses qui dérapent et prendre des actions correctives avant la fin du projet.

*   **Description :** Fournit des synthèses financières détaillées.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Budget" du chantier, une section "Synthèse Financière" affiche :
        *   `Total Prévu (Vente)` vs `Total Facturé` vs `Total Reste à Facturer`.
        *   `Total Déboursé Sec Prévu` vs `Total Déboursé Réel` vs `Reste à Dépenser`.
        *   `Marge Brute Prévue (€ et %)` vs `Marge Brute Actuelle (€ et %)`.
    *   Le tableau des `BudgetLine` permet de visualiser pour chaque ligne :
        *   Le `Déboursé Sec Prévu`.
        *   Le `Coût Réel Cumulé`.
        *   La `Différence (€)` et le `%` d'écart entre `Prévu` et `Réel`.
    *   Les lignes budgétaires présentant un écart significatif (définissable) sont visuellement mises en évidence (ex: couleur rouge).
    *   Je peux cliquer sur une `BudgetLine` pour voir toutes les `Expense` qui y sont rattachées.

---
Suite du document des User Stories détaillées.

---

### **User Stories Détaillées : Module de Gestion de Chantier (Suite)**

#### **2. Épopées (Epics) et User Stories Associées (Suite)**

---

##### **Épopée 4 : Gestion et Affectation des Ressources**
Cette épopée traite de l'**Ordonnancement** des ressources clés (personnel, matériel, sous-traitants) pour optimiser leur utilisation et assurer que les tâches ont bien les moyens nécessaires.

**US 4.1 : Affecter du Personnel à un Chantier/Tâche**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir assigner des employés (utilisateurs Beenaya) ou des équipes à des chantiers ou des tâches spécifiques,
*   **Afin de** clarifier les responsabilités, anticiper la charge de travail et assurer la bonne exécution des opérations.

*   **Description :** Permet la liaison entre les utilisateurs du `user-service` et les entités du `chantier-service`.
*   **Critères d'Acceptation :**
    *   Sur la fiche d'un chantier, je peux assigner un "Conducteur de Travaux" et un "Chef de Chantier" principaux via une liste de sélection (filtrée sur les utilisateurs du `user-service` ayant les rôles appropriés).
    *   Sur la fiche d'une tâche, je peux assigner un ou plusieurs "Membres d'équipe" (utilisateurs) ou une "Équipe" (prédéfinie) à la tâche.
    *   Lors de l'affectation, je peux voir si l'employé est déjà affecté à une autre tâche ou chantier sur la même période (alerte de conflit de planning).
    *   L'affectation enregistre les dates de début et de fin de l'engagement.
    *   Les affectations sont visibles dans la section "Ressources" du chantier et sur la fiche de chaque tâche.

**US 4.2 : Affecter du Matériel à un Chantier/Tâche**
*   **En tant que** Conducteur de Travaux ou Chef de Chantier,
*   **Je veux** pouvoir affecter du matériel de l'entreprise à un chantier ou à une tâche spécifique pour une période donnée,
*   **Afin de** m'assurer que le bon équipement est au bon endroit au bon moment et d'en suivre l'utilisation.

*   **Description :** Permet la réservation d'équipements du `material-service` pour un chantier.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Ressources" d'un chantier, un bouton "+ Affecter Matériel" est disponible.
    *   Je peux rechercher et sélectionner un équipement (`material-service`) dans la liste du parc matériel de l'entreprise.
    *   Lors de la sélection d'un équipement, le système affiche sa disponibilité pour les dates choisies (requête au `material-service`).
    *   Si l'équipement est déjà réservé, une alerte est affichée.
    *   Je spécifie les dates de début et de fin d'affectation de l'équipement au chantier.
    *   Je peux lier cette affectation à une tâche spécifique du chantier.
    *   L'affectation est enregistrée et visible sur la fiche du chantier et de la tâche.
    *   Le statut de l'équipement dans le `material-service` est automatiquement mis à jour à "En utilisation".

**US 4.3 : Gérer les Sous-Traitants sur une Tâche**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir désigner une entreprise sous-traitante comme responsable d'une tâche spécifique,
*   **Afin de** déléguer clairement les responsabilités, suivre les engagements contractuels et imputer les coûts de sous-traitance.

*   **Description :** Permet d'associer un `Tiers` de type "Sous-traitant" à une `Task`.
*   **Critères d'Acceptation :**
    *   Lors de la création ou modification d'une tâche, un champ de sélection "Sous-traitant" est disponible.
    *   La liste de sélection propose les `Tiers` ayant le statut "Sous-traitant" (`tiers-service`).
    *   Une fois un sous-traitant sélectionné, son nom est affiché sur la tâche.
    *   Je peux lier le contrat avec ce sous-traitant à la tâche ou au chantier (via `ged-service`).
    *   Toute dépense liée à ce sous-traitant peut être facilement imputée à la tâche concernée (US 3.2).

**US 4.4 : Consulter la Disponibilité des Ressources**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir consulter rapidement la disponibilité globale du personnel et du matériel,
*   **Afin de** planifier de futurs chantiers ou ajuster les ressources sur les projets en cours sans conflit.

*   **Description :** Fournit une vue agrégée sur l'occupation des ressources.
*   **Critères d'Acceptation :**
    *   Dans une section "Disponibilité des Ressources" (peut-être un tableau de bord global ou dans le module de planification), je peux voir :
        *   Pour le personnel : Un calendrier ou un tableau récapitulatif des disponibilités par employé/équipe (occupé sur quel chantier, disponible, en congés...).
        *   Pour le matériel : Un tableau de l'état du parc matériel (`material-service`) indiquant quels équipements sont "Disponibles", "En utilisation" (et sur quel chantier), "En maintenance" ou "Hors service".
    *   Je peux filtrer ces vues par période ou par type de ressource.

---

Suite du document des User Stories détaillées.

---

### **User Stories Détaillées : Module de Gestion de Chantier (Suite)**

#### **2. Épopées (Epics) et User Stories Associées (Suite)**

---

##### **Épopée 5 : Suivi d'Avancement et Reporting Terrain**
Cette épopée se concentre sur la **Coordination** des informations provenant du terrain et le **Pilotage** de l'avancement physique du chantier.

**US 5.1 : Mettre à Jour l'Avancement d'une Tâche (Via Mobile)**
*   **En tant que** Chef de Chantier,
*   **Je veux** pouvoir mettre à jour facilement le pourcentage d'avancement d'une tâche directement depuis mon smartphone ou ma tablette,
*   **Afin que** l'équipe au bureau ait une visibilité en temps réel sur la progression du chantier sans que j'aie besoin de passer des appels ou envoyer des emails.

*   **Description :** Interface simplifiée pour la saisie de l'avancement.
*   **Critères d'Acceptation :**
    *   Sur l'application mobile (ou interface web mobile-first), je peux accéder à la liste des tâches du chantier auquel je suis affecté.
    *   Pour chaque tâche, je peux voir son nom et son `%` d'avancement actuel.
    *   Je peux facilement modifier le `%` d'avancement d'une tâche (ex: via un curseur ou un champ numérique).
    *   Je peux marquer une tâche comme "Terminée" (ce qui met l'avancement à 100%).
    *   La mise à jour se synchronise instantanément avec la plateforme web.
    *   Le `%` d'avancement de la phase parente et du chantier global est automatiquement mis à jour.

**US 5.2 : Enregistrer une Entrée dans le Journal de Chantier**
*   **En tant que** Chef de Chantier,
*   **Je veux** pouvoir enregistrer quotidiennement des informations importantes sur le déroulement du chantier,
*   **Afin de** créer un historique traçable des événements, des effectifs et des travaux réalisés, utile pour le suivi et en cas de litige.

*   **Description :** Formulaire structuré pour la saisie quotidienne des informations du chantier.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Journal" de la fiche du chantier (web et mobile), un bouton "+ Nouvelle Entrée Journal" est présent.
    *   Un formulaire s'ouvre, pré-rempli avec la date du jour et mon nom d'utilisateur.
    *   Je peux saisir :
        *   Les conditions météorologiques du jour (ex: ensoleillé, pluvieux, couvert, vent fort).
        *   Le nombre d'effectifs internes présents.
        *   Le nombre d'effectifs des sous-traitants présents (avec possibilité de spécifier l'entreprise si plusieurs).
        *   Un champ texte libre pour décrire les "Travaux Réalisés".
        *   Un champ texte libre pour les "Événements / Remarques / Incidents" (ex: visite client, problème livraison, panne).
        *   Le matériel principal utilisé ce jour-là (champ libre ou sélection rapide).
    *   L'entrée est horodatée et signée par l'utilisateur.
    *   Les entrées sont affichées dans un fil chronologique inversé.

**US 5.3 : Ajouter des Photos au Journal de Chantier**
*   **En tant que** Chef de Chantier,
*   **Je veux** pouvoir joindre des photos aux entrées de mon journal de chantier,
*   **Afin de** documenter visuellement l'avancement, les problèmes ou les spécificités du jour, et fournir des preuves en cas de besoin.

*   **Description :** Permet d'uploader des images et de les lier au journal.
*   **Critères d'Acceptation :**
    *   Dans le formulaire de saisie du journal (US 5.2), une zone permet de joindre plusieurs photos (via capture d'appareil photo ou galerie).
    *   Chaque photo est automatiquement géolocalisée et horodatée au moment de la capture (si l'appareil le permet).
    *   Je peux ajouter une brève description à chaque photo.
    *   Les photos sont stockées dans le `ged-service` et leurs métadonnées sont liées à l'entrée du journal.
    *   Les photos sont affichées en vignette dans le fil du journal, et peuvent être agrandies en cliquant.

**US 5.4 : Générer un Rapport de Chantier (PDF)**
*   **En tant que** Conducteur de Travaux ou Gérant,
*   **Je veux** pouvoir générer un rapport récapitulatif des activités d'un chantier sur une période donnée,
*   **Afin de** le partager avec le client, l'architecte, ou l'archiver pour la traçabilité légale.

*   **Description :** Crée un document PDF formaté à partir des données du journal.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Journal" du chantier, un bouton "Générer Rapport PDF" est disponible.
    *   Je peux spécifier une période (dates de début et de fin).
    *   Le rapport PDF généré inclut :
        *   Le logo et les informations de l'entreprise (`Module 2`).
        *   Le nom et le numéro du chantier.
        *   La période couverte par le rapport.
        *   Pour chaque jour de la période : la date, la météo, les effectifs, les travaux réalisés, les événements/remarques, et les vignettes des photos (avec descriptions).
    *   Le PDF est téléchargeable ou peut être envoyé par email.
    *   Le PDF est automatiquement archivé dans le `ged-service` lié au chantier.

---

Absolument ! Excellente suggestion. Un rapport d'activité est complémentaire au journal de chantier et offre une vue plus synthétique et orientée management.

Je vais insérer cette nouvelle User Story dans l'Épopée 5, juste après la génération du rapport de chantier.

---

### **User Stories Détaillées : Module de Gestion de Chantier (Suite)**

#### **2. Épopées (Epics) et User Stories Associées (Suite)**

---

##### **Épopée 5 : Suivi d'Avancement et Reporting Terrain (Suite)**
Cette épopée se concentre sur la **Coordination** des informations provenant du terrain et le **Pilotage** de l'avancement physique du chantier.

**(US 5.1 à US 5.4 restent inchangées, voir la réponse précédente)**

**US 5.5 : Générer un Rapport d'Activité Détaillé (PDF)**
*   **En tant que** Gérant ou Conducteur de Travaux,
*   **Je veux** pouvoir générer un rapport d'activité synthétique et détaillé pour un chantier sur une période donnée,
*   **Afin de** présenter une vue globale des performances, des coûts et de l'avancement à des parties prenantes internes ou externes (direction, clients, investisseurs), complétant le journal de chantier quotidien.

*   **Description :** Crée un document PDF récapitulant les informations clés du chantier sur une période, avec des indicateurs de performance.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Reporting" (ou une section dédiée du tableau de bord) du chantier, un bouton "Générer Rapport d'Activité" est disponible.
    *   Je peux spécifier une période pour le rapport (ex: "Mois en cours", "Trimestre précédent", ou des dates personnalisées).
    *   Le rapport PDF généré inclut :
        *   Le logo et les informations de l'entreprise (`Module 2`).
        *   Le nom, le numéro et les dates du chantier.
        *   **Synthèse Budgétaire pour la Période :**
            *   Coût de la Main d'œuvre (prévu et réalisé pour la période).
            *   Coût des Fournitures (prévu et réalisé pour la période).
            *   Coût de la Sous-traitance (prévu et réalisé pour la période).
            *   Coûts "Autres" (prévu et réalisé pour la période).
            *   Total des dépenses pour la période.
            *   Total des montants facturés pour la période.
        *   **Avancement :**
            *   Avancement global du chantier au début et à la fin de la période du rapport.
            *   Liste des tâches terminées ou ayant eu un avancement significatif pendant la période.
        *   **Ressources :**
            *   Liste des principaux équipements utilisés pendant la période.
            *   Nombre moyen d'effectifs internes et sous-traitants par jour sur la période.
        *   **Événements Clés :** Un résumé des événements importants tirés du journal de chantier sur la période.
        *   **Graphiques (si pertinents) :** Évolution des coûts ou de l'avancement sur la période.
    *   Le PDF est téléchargeable et peut être envoyé par email.
    *   Le PDF est automatiquement archivé dans le `ged-service` lié au chantier.

---

**Note :** Cette nouvelle US est cruciale car elle permet d'agréger des données sur une période, ce qui est distinct du journal qui est plus un "log" événementiel. Elle exige des capacités de requêtage et de calcul plus avancées sur les données des dépenses et de l'avancement.

Parfait ! Terminons la liste des User Stories avec la dernière Épopée, cruciale pour la trésorerie de la PME.

---

### **User Stories Détaillées : Module de Gestion de Chantier (Suite)**

#### **2. Épopées (Epics) et User Stories Associées (Suite)**

---

##### **Épopée 6 : Facturation à l'Avancement**
Cette épopée se concentre sur la **Coordination** entre le suivi d'avancement du chantier et le processus de facturation administrative.

**US 6.1 : Visualiser l'Avancement Facturable**
*   **En tant que** Conducteur de Travaux ou Administratif,
*   **Je veux** pouvoir visualiser pour chaque chantier l'avancement cumulé des lignes de mon devis, ainsi que les montants correspondants qui sont éligibles à la facturation,
*   **Afin de** préparer rapidement une proposition de facture de situation et d'optimiser les appels de fonds.

*   **Description :** Une vue récapitulative des montants facturables.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Facturation" (ou "Situations") du chantier, un tableau affiche :
        *   Les lignes de prestations du devis initial (`BudgetLine` liées au `source_quote_id`).
        *   Le `Prix de Vente Total Prévu` pour chaque ligne.
        *   Le `% d'Avancement` actuel de la ligne (consolidé depuis l'avancement des tâches liées).
        *   Le `Montant Déjà Facturé` (tiré du `facturation-service`).
        *   Le `Montant Facturable Actuellement` pour cette situation (calculé comme `(Avancement actuel - Avancement déjà facturé) * Prix de Vente Total Prévu`).
        *   Le `Reste à Facturer` sur cette ligne.
    *   Un total du `Montant Facturable Actuellement` pour l'ensemble du chantier est affiché.

**US 6.2 : Générer une Proposition de Situation de Travaux**
*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir générer une proposition de facture de situation basée sur l'avancement réel du chantier,
*   **Afin de** transmettre rapidement et précisément les informations nécessaires à l'administratif pour l'émission de la facture officielle, sans erreur ni ressaisie.

*   **Description :** Lance le processus de création de facture dans le `facturation-service`.
*   **Critères d'Acceptation :**
    *   Dans la vue "Avancement Facturable" (US 6.1), un bouton "Créer une Situation de Travaux" est disponible.
    *   En cliquant, le système :
        *   **Propose les lignes à facturer :** Il agrège les `Montants Facturables Actuellement` par poste/lot, ou propose de générer des lignes détaillées par prestation.
        *   **Suggère la date :** La date du jour est pré-remplie.
        *   **Génère la requête :** Il assemble un payload avec toutes les informations nécessaires (client, chantier, lignes de facture, montant total) et l'envoie au `facturation-service` (`POST /api/v1/invoices/from-progress/`).
    *   Le `facturation-service` répond avec l'ID du brouillon de facture créé.
    *   Un message de succès apparaît, informant l'utilisateur que la proposition a été envoyée au service administratif pour validation.

**US 6.3 : Suivre le Statut de la Proposition de Facture**
*   **En tant que** Conducteur de Travaux ou Administratif,
*   **Je veux** pouvoir suivre le statut des propositions de factures de situation liées à mon chantier,
*   **Afin de** savoir si elles ont été validées, envoyées, ou si un problème est survenu.

*   **Description :** Affiche le lien et le statut de la facture générée.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Facturation" du chantier, une section "Historique des Situations" liste toutes les propositions de facture qui ont été générées.
    *   Pour chaque proposition, le système affiche :
        *   La date de création de la proposition.
        *   Le montant proposé.
        *   Le lien vers la facture correspondante dans le `facturation-service`.
        *   Le statut actuel de la facture (ex: "Brouillon", "Émise", "Payée", "Annulée par Avoir", via consultation du `facturation-service`).
    *   En cas d'erreur lors de la création de la proposition (réponse du `facturation-service` non 2xx), un message d'erreur clair est affiché et consigné.

---

### **3. Dépendances et Hypothèses Générales**

*   **Authentification et Autorisation :** L'authentification (JWT) et l'autorisation (RBAC) sont gérées par des modules transverses (`auth-service`, `user-service`) et un API Gateway. Le `chantier-service` se contente de consommer les informations de l'utilisateur (ID, organisation ID, rôles) via le JWT.
*   **Communication Inter-Services :** Toutes les communications entre microservices se font via API RESTful (HTTP/JSON).
*   **Données Multi-Tenant :** Toutes les données doivent être cloisonnées par `organization_id`. Chaque requête API doit implicitement filtrer les données à l'aide de l'`organization_id` de l'utilisateur.
*   **Disponibilité des Services Tiers :** Il est supposé que les services dépendants (`devis-service`, `tiers-service`, `planning-service`, `stock-service`, `material-service`, `facturation-service`, `ged-service`, `reporting-service`) sont disponibles et répondent selon leurs contrats d'API respectifs. Des stratégies de résilience (timeouts, retries, circuit breakers) seront mises en place.
*   **Données Initiales :** Le système de `users`, `roles`, `tiers`, `materials` et `devis` doit être pré-alimenté pour permettre le fonctionnement optimal de ce module.

---

---

