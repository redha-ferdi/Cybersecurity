# PB-005 — Alerte PowerShell

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Champ | Valeur |
|---|---|
| Version | 1.0 — pédagogique |
| Priorité initiale indicative | P2 (réévaluer selon impact) |
| Déclencheur | Signal de télémétrie PowerShell ou EDR ; le laboratoire ne classe pas les commandes réelles. |
| Propriétaire de procédure | Responsable SOC / RSSI (rôle proposé) |
| Correspondance laboratoire | PR-005 |

## 1. Périmètre et prérequis

Exercice reproductible : le signal correspondant existe dans le corpus fictif. Les actions de réponse restent simulées ; les requêtes éditeurs nécessitent une instance autorisée et une validation native. Choisir un SIEM, ne pas lancer les cinq simultanément.

Préparer un ticket, les accès de lecture approuvés, le propriétaire de l’actif, l’inventaire, la politique de conservation et les procédures de changement. Ne pas utiliser de données réelles dans le dépôt public.

## 2. Outils prescrits

SIEM, EDR, journaux PowerShell/Windows, inventaire logiciels, ITSM.

### Recherche SIEM

- Splunk Cloud : [SPL PR-005](../../05-SIEM-Cloud/Splunk-Cloud/SPL-Queries/PR-005.spl).
- Google SecOps : [YARA-L PR-005](../../05-SIEM-Cloud/Google-Chronicle/YARA-L-Rules/PR-005.yaral).
- Splunk Enterprise : [SPL PR-005](../../06-SIEM-OnPremise/Splunk-Enterprise/SPL-Queries/PR-005.spl).
- Wazuh : [règles XML](../../06-SIEM-OnPremise/Wazuh/Rules/local_rules.xml), identifiant 110105.
- QRadar : [AQL PR-005](../../06-SIEM-OnPremise/IBM-QRadar/AQL-Queries/PR-005.aql).

## 3. Procédure opérationnelle

| Étape | Responsable proposé | Action et outil | Résultat / contrôle |
|---|---|---|---|
| 1 — Détection et triage | SOC N1 | Identifier hôte, utilisateur, produit émetteur, horodatage et contexte du processus ; conserver la télémétrie. | Ticket horodaté, signal et source identifiés. |
| 2 — Investigation | SOC N2 + propriétaire | Vérifier script signé ou référencé, tâche d’administration approuvée et alertes EDR liées ; analyser hors production sans exécuter le contenu suspect. | Hypothèses et preuves recoupées ; périmètre provisoire. |
| 3 — Confinement | Responsable incident + équipe habilitée | Demander isolation ciblée du poste si activité malveillante crédible ; coordonner avec exploitation pour un serveur critique. | Autorisation, impact et retour arrière documentés. |
| 4 — Éradication / correction | Équipe technique habilitée | Faire traiter l’artefact ou corriger la configuration par l’équipe EDR ; revoir les droits et tâches concernées. | Correctif vérifié, cause confirmée ou incertitude explicitée. |
| 5 — Reprise | Exploitation + métier | Vérifier état EDR, bon fonctionnement applicatif et absence de nouveaux indicateurs. | Contrôles techniques et validation métier. |
| 6 — Clôture et amélioration | Responsable incident / RSSI | Revoir la [fiche incident](fiche-incident.md), renseigner le résultat, les écarts et les actions d’amélioration. | Acceptation du risque résiduel et suivi attribué. |

Aucun outil de ce laboratoire ne réalise automatiquement les étapes 3 à 5. Les actions impactantes exigent l'autorisation de la personne habilitée ; en urgence suivre la procédure d'incident majeure approuvée.

## 4. Décisions et escalade

- **Faux positif possible :** Script d’inventaire signé et approuvé générant un signal : confirmer le contexte.
- **Escalade :** Processus lié à propagation, identifiants ou serveur critique : P1.
- **Clôture :** Origine et effet documentés ; hôte autorisé à revenir en service.

Si l’information est insuffisante, conserver le statut « suspicion / à investiguer », signaler les limites et attribuer le suivi. L'absence de nouvelle alerte ne prouve pas seule l'absence de compromission.

## 5. Preuves à préserver

Événements EDR/PowerShell autorisés à conserver, arbre de processus, signature/empreinte, ticket.

Dans un espace de preuve autorisé : conserver la provenance, l’heure UTC, le collecteur, le chemin ou identifiant, l’empreinte si calculable et les transferts. Minimiser les données personnelles et ne pas publier de secrets. Utiliser le [registre de preuves](evidence-register.csv).

## 6. Exercice et validation

- Cas positif : simuler le déclencheur ci-dessus ; noter le triage et les rôles sollicités.
- Cas négatif : jouer le scénario bénin ; vérifier qu’aucune mesure disruptive n’est proposée sans justification.
- Vérifier les critères de clôture et documenter les points non démontrés.
- Pour les cas PR-001 à PR-008, le [rapport synthétique](../../12-pinkred-SIEM-Simulator/reports/sample-report.json) fournit les identifiants des événements, pas les résultats de remédiation.

Référence générale : [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Ce playbook original n’est ni une procédure validée en production ni une attestation de conformité.

---
Brand: pinkred · Redha Ferdi · 2026
