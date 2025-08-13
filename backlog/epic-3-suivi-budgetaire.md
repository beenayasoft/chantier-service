# Épopée 3 : Suivi Budgétaire et Imputation des Dépenses

Cette épopée concerne le **Pilotage** financier du chantier, permettant de suivre la rentabilité et de contrôler les coûts.

---

## US 3.1 : Visualiser le Budget Initial du Chantier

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

---

## US 3.2 : Imputer une Dépense Manuellement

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

---

## US 3.3 : Imputer Automatiquement les Coûts de Main d'Œuvre (Intégration Planning)

*   **En tant que** Conducteur de Travaux,
*   **Je veux** que les heures de travail validées pour mon personnel soient automatiquement converties en coûts et imputées aux bonnes lignes budgétaires de mon chantier,
*   **Afin de** ne pas avoir à saisir manuellement ces coûts et de disposer d'un suivi précis et en temps réel de mes dépenses de main d'œuvre.

*   **Description :** Le `planning-service` pousse les coûts de main d'œuvre vers le `chantier-service`.
*   **Critères d'Acceptation :**
    *   Lorsqu'une feuille de temps ou une affectation de personnel sur une tâche d'un chantier est validée dans le `planning-service`, le coût horaire associé à l'employé est multiplié par le nombre d'heures.
    *   Ce coût est ensuite automatiquement envoyé (`POST /sites/{site_id}/expenses/`) au `chantier-service` avec le `type: LABOR`, une description et le `budget_line_id` concerné (si l'affectation est liée à une tâche elle-même liée à une ligne budgétaire).
    *   La dépense apparaît dans la liste des "Dépenses Réelles" du budget du chantier et dans son "Fil d'Activité Récent".
    *   Le "Coût Réel" de la `BudgetLine` et du chantier est automatiquement mis à jour.

---

## US 3.4 : Imputer Automatiquement les Coûts de Matériaux (Intégration Stock)

*   **En tant que** Conducteur de Travaux,
*   **Je veux** que les matériaux qui sortent de mon stock pour un chantier soient automatiquement valorisés en coûts et imputés aux bonnes lignes budgétaires,
*   **Afin de** suivre précisément les dépenses de matériaux sans saisie manuelle et avoir une vue à jour de mon budget.

*   **Description :** Le `stock-service` pousse les coûts des matériaux consommés vers le `chantier-service`.
*   **Critères d'Acceptation :**
    *   Lorsqu'une sortie de stock est enregistrée dans le `stock-service` et qu'elle est affectée à un chantier (via un bon de sortie ou une demande d'approvisionnement), la valeur des matériaux sortis est calculée (quantité * prix d'achat).
    *   Ce coût est ensuite automatiquement envoyé (`POST /sites/{site_id}/expenses/`) au `chantier-service` avec le `type: SUPPLY`, une description et le `budget_line_id` concerné (si la sortie est liée à une tâche ou un besoin précis).
    *   La dépense apparaît dans la liste des "Dépenses Réelles" du budget du chantier et dans son "Fil d'Activité Récent".
    *   Le "Coût Réel" de la `BudgetLine` et du chantier est automatiquement mis à jour.

---

## US 3.5 : Consulter la Marge et les Écarts Budgétaires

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
