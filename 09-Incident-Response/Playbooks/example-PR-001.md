# Exercice de triage reproductible PR-001

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

**Données réellement présentes dans le corpus synthétique :**

- Alerte AL-0001 ; règle PR-001 ; 2026-12-28T08:06:16Z.
- Compte fictif : lab-svc ; IP documentaire : 198.51.100.24 ; source : vpn.
- 5 événements : EV-0022, EV-0024, EV-0027, EV-0028, EV-0031.
- Statut moteur : review_required ; aucun incident confirmé.

**Procédure :** depuis racine, exécuter `python 12-pinkred-SIEM-Simulator/src/pinkred_siem.py` puis ouvrir le dashboard local. Rechercher AL-0001 et afficher ses événements. Comparer les événements aux seuils PR-001. Appliquer [PB-001](PB-001-Repeated-Login-Failures.md) : identifier la cause possible, demander validation propriétaire, évaluer priorité. Les étapes d’accès, de confinement, de correction et de reprise sont sur table : aucun compte n’existe réellement et aucune action n’est exécutée.

**Résultat attendu :** les 5 événements sont retrouvés, l'alerte est documentée et l'analyste conserve un statut de suspicion faute de confirmation. Le groupe fictif lab-boundary ne franchit pas le seuil fixe de ce moteur. Distinguer comportement du moteur local et fenêtre glissante de produits natifs.

---
Brand: pinkred · Redha Ferdi · 2026
