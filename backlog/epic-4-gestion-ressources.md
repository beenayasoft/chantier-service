# Épopée 4 : Gestion et Affectation des Ressources

Cette épopée traite de l'**Ordonnancement** des ressources clés (personnel, matériel, sous-traitants) pour optimiser leur utilisation et assurer que les tâches ont bien les moyens nécessaires.

---

## US 4.1 : Affecter du Personnel à un Chantier/Tâche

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

---

## US 4.2 : Affecter du Matériel à un Chantier/Tâche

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

---

## US 4.3 : Gérer les Sous-Traitants sur une Tâche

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

---

## US 4.4 : Consulter la Disponibilité des Ressources

*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir consulter rapidement la disponibilité globale du personnel et du matériel,
*   **Afin de** planifier de futurs chantiers ou ajuster les ressources sur les projets en cours sans conflit.

*   **Description :** Fournit une vue agrégée sur l'occupation des ressources.
*   **Critères d'Acceptation :**
    *   Dans une section "Disponibilité des Ressources" (peut-être un tableau de bord global ou dans le module de planification), je peux voir :
        *   Pour le personnel : Un calendrier ou un tableau récapitulatif des disponibilités par employé/équipe (occupé sur quel chantier, disponible, en congés...).
        *   Pour le matériel : Un tableau de l'état du parc matériel (`material-service`) indiquant quels équipements sont "Disponibles", "En utilisation" (et sur quel chantier), "En maintenance" ou "Hors service".
    *   Je peux filtrer ces vues par période ou par type de ressource.
