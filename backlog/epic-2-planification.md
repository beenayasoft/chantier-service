# Épopée 2 : Planification du Travail (Phases, Tâches, Dépendances)

Cette épopée se concentre sur l'**Ordonnancement** détaillé du travail, permettant aux utilisateurs de structurer, séquencer et visualiser le déroulement d'un chantier.

---

## US 2.1 : Décomposer le Chantier en Phases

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

---

## US 2.2 : Définir les Tâches au sein des Phases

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

---

## US 2.3 : Gérer les Dépendances entre les Tâches

*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir définir des relations de dépendance "Fin-à-Début" entre les tâches,
*   **Afin de** m'assurer que les travaux sont planifiés dans le bon ordre logique et d'éviter les erreurs de séquençage.

*   **Description :** Permet de créer un lien où une tâche ne peut commencer qu'après la fin d'une autre.
*   **Critères d'Acceptation :**
    *   Dans la vue de planification (Gantt ou tableau), je peux sélectionner une tâche et la désigner comme "prédécesseur" ou "successeur" d'une autre.
    *   Une fois une dépendance établie, la date de début du successeur ne peut pas être antérieure à la date de fin du prédécesseur. Si je tente de le faire, un avertissement ou un blocage se produit.
    *   La visualisation du planning (Gantt) affiche clairement ces dépendances (par des flèches par exemple).
    *   Je peux supprimer une dépendance existante.

---

## US 2.4 : Visualiser le Planning (Diagramme de Gantt Simple)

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

---

## US 2.5 : Recaler le Planning en cas de Retard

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
