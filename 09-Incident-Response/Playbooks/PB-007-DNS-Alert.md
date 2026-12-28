# PB-007 — Activité DNS suspecte

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Champ | Valeur |
|---|---|
| Version | 1.0 — pédagogique |
| Priorité initiale indicative | P2 (réévaluer selon impact) |
| Déclencheur | Alerte DNS préclassée, sans preuve autonome de canal de commande. |
| Propriétaire de procédure | Responsable SOC / RSSI (rôle proposé) |
| Correspondance laboratoire | PR-007 |

## 1. Périmètre et prérequis

Exercice reproductible : le signal correspondant existe dans le corpus fictif. Les actions de réponse restent simulées ; les requêtes éditeurs nécessitent une instance autorisée et une validation native. Choisir un SIEM, ne pas lancer les cinq simultanément.

Préparer un ticket, les accès de lecture approuvés, le propriétaire de l’actif, l’inventaire, la politique de conservation et les procédures de changement. Ne pas utiliser de données réelles dans le dépôt public.

## 2. Outils prescrits

SIEM, DNS resolver, proxy/firewall, EDR, inventaire réseau, ITSM.

### Recherche SIEM

- Splunk Cloud : [SPL PR-007](../../05-SIEM-Cloud/Splunk-Cloud/SPL-Queries/PR-007.spl).
- Google SecOps : [YARA-L PR-007](../../05-SIEM-Cloud/Google-Chronicle/YARA-L-Rules/PR-007.yaral).
- Splunk Enterprise : [SPL PR-007](../../06-SIEM-OnPremise/Splunk-Enterprise/SPL-Queries/PR-007.spl).
- Wazuh : [règles XML](../../06-SIEM-OnPremise/Wazuh/Rules/local_rules.xml), identifiant 110107.
- QRadar : [AQL PR-007](../../06-SIEM-OnPremise/IBM-QRadar/AQL-Queries/PR-007.aql).

## 3. Procédure opérationnelle

| Étape | Responsable proposé | Action et outil | Résultat / contrôle |
|---|---|---|---|
| 1 — Détection et triage | SOC N1 | Identifier domaine, client, résolveur, heure, volume et réponse ; consigner le signal fournisseur. | Ticket horodaté, signal et source identifiés. |
| 2 — Investigation | SOC N2 + propriétaire | Examiner réputation via sources approuvées sans visiter ni exécuter le domaine ; comparer usage métier et alertes endpoint. | Hypothèses et preuves recoupées ; périmètre provisoire. |
| 3 — Confinement | Responsable incident + équipe habilitée | Proposer filtrage DNS ciblé ou restriction d’hôte si justifié ; demander validation réseau et anticiper impact métier. | Autorisation, impact et retour arrière documentés. |
| 4 — Éradication / correction | Équipe technique habilitée | Corriger l’hôte affecté via EDR/IT et faire ajuster la politique DNS par réseau ; valider exception si faux positif. | Correctif vérifié, cause confirmée ou incertitude explicitée. |
| 5 — Reprise | Exploitation + métier | Vérifier résolution des services légitimes, disparition des alertes confirmées et état de l’hôte. | Contrôles techniques et validation métier. |
| 6 — Clôture et amélioration | Responsable incident / RSSI | Revoir la [fiche incident](fiche-incident.md), renseigner le résultat, les écarts et les actions d’amélioration. | Acceptation du risque résiduel et suivi attribué. |

Aucun outil de ce laboratoire ne réalise automatiquement les étapes 3 à 5. Les actions impactantes exigent l'autorisation de la personne habilitée ; en urgence suivre la procédure d'incident majeure approuvée.

## 4. Décisions et escalade

- **Faux positif possible :** Service de télémétrie SaaS autorisé ou domaine nouveau légitime.
- **Escalade :** Domaine associé à compromission confirmée, plusieurs hôtes ou actif critique : P1 selon impact.
- **Clôture :** Décision de filtrage tracée, cause analysée, vérifications post-changement réussies.

Si l’information est insuffisante, conserver le statut « suspicion / à investiguer », signaler les limites et attribuer le suivi. L'absence de nouvelle alerte ne prouve pas seule l'absence de compromission.

## 5. Preuves à préserver

Journal DNS, ETL/horodatage, hôte, verdict de réputation approuvé, alertes EDR corrélées.

Dans un espace de preuve autorisé : conserver la provenance, l’heure UTC, le collecteur, le chemin ou identifiant, l’empreinte si calculable et les transferts. Minimiser les données personnelles et ne pas publier de secrets. Utiliser le [registre de preuves](evidence-register.csv).

## 6. Exercice et validation

- Cas positif : simuler le déclencheur ci-dessus ; noter le triage et les rôles sollicités.
- Cas négatif : jouer le scénario bénin ; vérifier qu’aucune mesure disruptive n’est proposée sans justification.
- Vérifier les critères de clôture et documenter les points non démontrés.
- Pour les cas PR-001 à PR-008, le [rapport synthétique](../../12-pinkred-SIEM-Simulator/reports/sample-report.json) fournit les identifiants des événements, pas les résultats de remédiation.

Référence générale : [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Ce playbook original n’est ni une procédure validée en production ni une attestation de conformité.

---
Brand: pinkred · Redha Ferdi · 2026
