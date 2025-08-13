# Épopée 5 : Suivi d'Avancement et Reporting Terrain

Cette épopée se concentre sur la **Coordination** des informations provenant du terrain et le **Pilotage** de l'avancement physique du chantier.

---

## US 5.1 : Mettre à Jour l'Avancement d'une Tâche (Via Mobile)

*   **En tant que** Chef de Chantier,
*   **Je veux** pouvoir mettre à jour facilement le pourcentage d'avancement d'une tâche directement depuis mon smartphone ou ma tablette,
*   **Afin que** l'information soit saisie en temps réel sur le terrain et que le suivi soit toujours à jour.

*   **Description :** Permet une saisie rapide de l'avancement d'une `Task`.
*   **Critères d'Acceptation :**
    *   L'interface mobile affiche les tâches du jour ou de la semaine pour le Chef de Chantier connecté.
    *   Pour chaque tâche, un curseur (slider) ou un champ de saisie simple permet d'indiquer le `%` d'avancement.
    *   En mettant à jour l'avancement, la date de la mise à jour est enregistrée.
    *   Le statut de la tâche peut être changé manuellement (ex: de "En cours" à "Terminée").
    *   La mise à jour est immédiatement visible sur le cockpit du chantier (US 1.4) et dans le planning (US 2.4).

---

## US 5.2 : Enregistrer une Entrée dans le Journal de Chantier

*   **En tant que** Chef de Chantier ou Conducteur de Travaux,
*   **Je veux** pouvoir ajouter des entrées textuelles dans un journal de chantier numérique,
*   **Afin de** consigner les événements importants, les décisions, les problèmes rencontrés et de garder une trace écrite de la vie du chantier.

*   **Description :** Crée une `SiteLogEntry` de type texte.
*   **Critères d'Acceptation :**
    *   Dans le chantier, un onglet "Journal" est disponible.
    *   Un bouton "+ Nouvelle Entrée" permet d'ouvrir un champ de texte.
    *   Chaque entrée est automatiquement horodatée et l'auteur est identifié.
    *   Je peux catégoriser l'entrée (ex: "Météo", "Sécurité", "Décision Client", "Problème Technique").
    *   Les entrées sont affichées dans un ordre chronologique inversé.
    *   Les entrées importantes peuvent être épinglées en haut du journal.

---

## US 5.3 : Ajouter des Photos au Journal de Chantier

*   **En tant que** Chef de Chantier,
*   **Je veux** pouvoir prendre des photos avec mon smartphone et les ajouter directement au journal de chantier, avec une légende,
*   **Afin de** documenter visuellement l'avancement, prouver la bonne exécution ou signaler une non-conformité.

*   **Description :** Crée une `SiteLogEntry` de type image.
*   **Critères d'Acceptation :**
    *   Depuis l'interface mobile du journal de chantier, un bouton "Ajouter une Photo" est présent.
    *   Je peux soit prendre une nouvelle photo, soit en sélectionner une depuis la galerie de mon appareil.
    *   Je peux ajouter une description textuelle à la photo.
    *   La photo est automatiquement horodatée, géolocalisée (si possible/autorisé) et l'auteur est identifié.
    *   La photo et sa légende apparaissent dans le flux du journal de chantier.
    *   Les photos sont stockées dans le `ged-service` et liées au chantier.

---

## US 5.4 : Générer un Rapport de Chantier (PDF)

*   **En tant que** Conducteur de Travaux,
*   **Je veux** pouvoir générer un rapport de chantier simple en PDF à une date donnée,
*   **Afin de** le partager avec le client, l'architecte ou la direction pour faire un point formel sur l'avancement.

*   **Description :** Compile les informations clés du chantier dans un document PDF.
*   **Critères d'Acceptation :**
    *   Sur la fiche du chantier, un bouton "Générer un Rapport" est disponible.
    *   Je peux sélectionner une période pour le rapport (ex: la semaine dernière).
    *   Le rapport PDF généré contient au minimum :
        *   En-tête avec le nom du chantier, le client, la date du rapport.
        *   Un résumé des KPIs (avancement, budget).
        *   La liste des tâches terminées ou en cours sur la période.
        *   Les entrées du journal de chantier et les photos de la période.
    *   Le rapport est téléchargeable et peut être stocké dans la GED du chantier.
