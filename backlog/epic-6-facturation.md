# Épopée 6 : Facturation à l'Avancement

Cette épopée se concentre sur le **Pilotage** financier en facilitant la facturation progressive du client en fonction du travail réellement accompli.

---

## US 6.1 : Visualiser l'Avancement Facturable

*   **En tant que** Gérant ou Administratif,
*   **Je veux** pouvoir visualiser clairement ce qui a été accompli sur le chantier mais pas encore facturé,
*   **Afin de** préparer mes situations de travaux et de m'assurer que je n'oublie rien.

*   **Description :** Fournit une synthèse de l'avancement valorisé au prix de vente.
*   **Critères d'Acceptation :**
    *   Dans l'onglet "Facturation" du chantier, une vue montre pour chaque `BudgetLine` :
        *   Le `Prix de Vente Total Prévu`.
        *   Le `% d'Avancement` de la prestation (basé sur l'avancement des tâches liées).
        *   La `Valeur Réalisée` (Prix de Vente * % Avancement).
        *   Le `Total Déjà Facturé` pour cette ligne.
        *   Le `Montant Facturable` (Valeur Réalisée - Total Déjà Facturé).
    *   Un total global du "Montant Facturable" pour l'ensemble du chantier est clairement visible.

---

## US 6.2 : Générer une Proposition de Situation de Travaux

*   **En tant que** Gérant ou Administratif,
*   **Je veux** pouvoir générer une proposition de facture (situation de travaux) basée sur l'avancement constaté,
*   **Afin de** simplifier et d'accélérer le processus de facturation.

*   **Description :** Crée une ébauche de facture dans le `facturation-service`.
*   **Critères d'Acceptation :**
    *   Un bouton "Créer une Situation de Travaux" est disponible dans l'onglet "Facturation".
    *   Le système propose une nouvelle facture pré-remplie avec les lignes facturables (celles où `Montant Facturable > 0`).
    *   Je peux ajuster les quantités ou les pourcentages à facturer sur cette situation avant de la valider.
    *   Une fois la proposition validée, une demande de création de facture est envoyée au `facturation-service` avec les détails nécessaires.
    *   La proposition de facture est liée au chantier.

---

## US 6.3 : Suivre le Statut de la Proposition de Facture

*   **En tant que** Gérant ou Administratif,
*   **Je veux** pouvoir suivre le statut de mes propositions de factures (envoyée, payée, en retard),
*   **Afin de** gérer ma trésorerie et de relancer les clients si nécessaire.

*   **Description :** Affiche l'état des factures liées au chantier.
*   **Critères d'Acceptation :**
    *   L'onglet "Facturation" du chantier liste toutes les situations de travaux émises.
    *   Pour chaque situation, je peux voir son statut (ex: "Brouillon", "Envoyée", "Payée", "En Retard"), qui est récupéré depuis le `facturation-service`.
    *   Je peux cliquer sur une facture pour être redirigé vers sa fiche détaillée dans le `facturation-service`.
    *   Les montants "Total Facturé" sur le cockpit et le budget du chantier sont mis à jour en fonction des factures validées.
