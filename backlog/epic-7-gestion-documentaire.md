# Épopée 7 : Gestion Documentaire et Communication

Cette épopée se concentre sur la **Coordination** en centralisant les documents et la communication autour du chantier.

---

## US 7.1 : Lier des Documents au Chantier/Tâche

*   **En tant que** Conducteur de Travaux ou Administratif,
*   **Je veux** pouvoir téléverser et lier des documents (plans, contrats, fiches techniques) à un chantier ou à une tâche spécifique,
*   **Afin que** toute l'information documentaire soit centralisée et accessible au même endroit.

*   **Description :** Intégration avec le `ged-service` pour lier des fichiers.
*   **Critères d'Acceptation :**
    *   Un onglet "Documents" est disponible sur la fiche du chantier.
    *   Un bouton "Ajouter un Document" permet de téléverser un fichier.
    *   Lors du téléversement, je peux donner un nom au document, le catégoriser (ex: "Plan", "Contrat", "Photo") et le lier à une tâche spécifique si besoin.
    *   Les documents sont stockés dans le `ged-service` avec une référence au chantier/tâche.

---

## US 7.2 : Consulter les Documents Liés

*   **En tant que** n'importe quel utilisateur ayant accès au chantier,
*   **Je veux** pouvoir consulter et télécharger facilement tous les documents liés au chantier,
*   **Afin d'**accéder rapidement à l'information dont j'ai besoin sans avoir à la chercher ailleurs.

*   **Description :** Affiche la liste des documents du chantier.
*   **Critères d'Acceptation :**
    *   L'onglet "Documents" affiche la liste de tous les fichiers liés au chantier.
    *   Je peux rechercher des documents par nom ou filtrer par catégorie.
    *   Chaque document est téléchargeable en un clic.
    *   Si je consulte une tâche, je vois directement les documents qui lui sont spécifiquement liés.

---

## US 7.3 : Visualiser le Fil d'Activité Général du Chantier

*   **En tant que** Conducteur de Travaux,
*   **Je veux** visualiser un fil d'activité chronologique de tout ce qui s'est passé sur le chantier,
*   **Afin d'**avoir une vue d'ensemble rapide et complète de l'historique du projet.

*   **Description :** Agrège toutes les notifications et événements importants.
*   **Critères d'Acceptation :**
    *   Le "Fil d'Activité Récent" sur le cockpit (US 1.4) peut être étendu pour voir l'historique complet.
    *   Ce fil agrège : 
        *   Les entrées du journal de chantier (texte et photos).
        *   Les dépenses imputées (manuelles et automatiques).
        *   Les changements de statut de tâches importantes.
        *   Les documents ajoutés.
        *   Les affectations de ressources clés.
    *   Le fil d'activité est filtrable par type d'événement.
