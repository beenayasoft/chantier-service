# Épopée 1 : Création et Vue d'Ensemble du Chantier

Cette épopée couvre les fonctionnalités permettant d'initier un nouveau chantier dans Beenaya et d'accéder à ses informations de base et à une vue synthétique.

---

## US 1.1 : Créer un Chantier Manuellement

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

---

## US 1.2 : Créer un Chantier depuis une Opportunité Acceptée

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

---

## US 1.3 : Visualiser la Liste des Chantiers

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

---

## US 1.4 : Consulter les Détails d'un Chantier (le "Cockpit")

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
