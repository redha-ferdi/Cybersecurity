# PB-010 — Ransomware

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Champ | Valeur |
|---|---|
| Version | 1.0 — pédagogique |
| Priorité initiale indicative | P1 (réévaluer selon impact) |
| Déclencheur | Chiffrement inattendu, note de rançon ou signaux EDR concordants. |
| Propriétaire de procédure | Responsable SOC / RSSI (rôle proposé) |
| Correspondance laboratoire | Aucune règle dédiée |

## 1. Périmètre et prérequis

Exercice sur table uniquement. Le scénario n’a pas de signal dédié dans le corpus V2.1 ; aucune détection ni remédiation testée.

Préparer un ticket, les accès de lecture approuvés, le propriétaire de l’actif, l’inventaire, la politique de conservation et les procédures de changement. Ne pas utiliser de données réelles dans le dépôt public.

## 2. Outils prescrits

EDR, SIEM, sauvegardes, hyperviseur, supervision, ITSM/crise.

### Recherche SIEM

Pas de règle dédiée dans le moteur V2.1. Utiliser les journaux du SIEM et de l’outil primaire selon mappings validés localement ; ne pas supposer que le simulateur détecte ce cas.

## 3. Procédure opérationnelle

| Étape | Responsable proposé | Action et outil | Résultat / contrôle |
|---|---|---|---|
| 1 — Détection et triage | SOC N1 | Déclencher coordination crise ; identifier services touchés et actifs critiques ; établir chronologie UTC et protéger preuves. | Ticket horodaté, signal et source identifiés. |
| 2 — Investigation | SOC N2 + propriétaire | Examiner propagation, comptes, sauvegardes et accès distants ; distinguer chiffrement légitime et incident ; ne pas exécuter l’artefact. | Hypothèses et preuves recoupées ; périmètre provisoire. |
| 3 — Confinement | Responsable incident + équipe habilitée | Faire isoler les systèmes affectés par équipes autorisées ; préserver les preuves et les sauvegardes ; arbitrer les dépendances critiques avec métier et exploitation. | Autorisation, impact et retour arrière documentés. |
| 4 — Éradication / correction | Équipe technique habilitée | Reconstruire ou nettoyer selon stratégie validée ; corriger cause confirmée, revoir secrets et sessions sous contrôle IAM ; sélectionner sauvegardes vérifiées. | Correctif vérifié, cause confirmée ou incertitude explicitée. |
| 5 — Reprise | Exploitation + métier | Restaurer progressivement en zone contrôlée, vérifier intégrité, sécurité, RPO/RTO et fonctionnement métier avant réouverture. | Contrôles techniques et validation métier. |
| 6 — Clôture et amélioration | Responsable incident / RSSI | Revoir la [fiche incident](fiche-incident.md), renseigner le résultat, les écarts et les actions d’amélioration. | Acceptation du risque résiduel et suivi attribué. |

Aucun outil de ce laboratoire ne réalise automatiquement les étapes 3 à 5. Les actions impactantes exigent l'autorisation de la personne habilitée ; en urgence suivre la procédure d'incident majeure approuvée.

## 4. Décisions et escalade

- **Faux positif possible :** Opération de chiffrement prévue et validée ; conserver la vérification, pas de confinement non nécessaire.
- **Escalade :** Activation immédiate cellule crise et responsable incident ; coordination juridique/DPO et prestataires selon contexte.
- **Clôture :** Services restaurés et validés, cause traitée, surveillance renforcée et risque résiduel acté.

Si l’information est insuffisante, conserver le statut « suspicion / à investiguer », signaler les limites et attribuer le suivi. L'absence de nouvelle alerte ne prouve pas seule l'absence de compromission.

## 5. Preuves à préserver

Alertes EDR, chronologie, périmètre, inventaire de sauvegardes, décisions, rapports d’intégrité et restauration.

Dans un espace de preuve autorisé : conserver la provenance, l’heure UTC, le collecteur, le chemin ou identifiant, l’empreinte si calculable et les transferts. Minimiser les données personnelles et ne pas publier de secrets. Utiliser le [registre de preuves](evidence-register.csv).

## 6. Exercice et validation

- Cas positif : simuler le déclencheur ci-dessus ; noter le triage et les rôles sollicités.
- Cas négatif : jouer le scénario bénin ; vérifier qu’aucune mesure disruptive n’est proposée sans justification.
- Vérifier les critères de clôture et documenter les points non démontrés.
- Pour les cas PR-001 à PR-008, le [rapport synthétique](../../12-pinkred-SIEM-Simulator/reports/sample-report.json) fournit les identifiants des événements, pas les résultats de remédiation.

Référence générale : [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Ce playbook original n’est ni une procédure validée en production ni une attestation de conformité.

---
Brand: pinkred · Redha Ferdi · 2026
