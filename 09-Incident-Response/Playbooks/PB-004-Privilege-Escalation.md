# PB-004 — Modification de privilèges sensibles

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Champ | Valeur |
|---|---|
| Version | 1.0 — pédagogique |
| Priorité initiale indicative | P2 (réévaluer selon impact) |
| Déclencheur | Ajout ou changement signalé sur un rôle/groupe sensible. |
| Propriétaire de procédure | Responsable SOC / RSSI (rôle proposé) |
| Correspondance laboratoire | PR-004 |

## 1. Périmètre et prérequis

Exercice reproductible : le signal correspondant existe dans le corpus fictif. Les actions de réponse restent simulées ; les requêtes éditeurs nécessitent une instance autorisée et une validation native. Choisir un SIEM, ne pas lancer les cinq simultanément.

Préparer un ticket, les accès de lecture approuvés, le propriétaire de l’actif, l’inventaire, la politique de conservation et les procédures de changement. Ne pas utiliser de données réelles dans le dépôt public.

## 2. Outils prescrits

SIEM, audit AD/IdP, PAM/PIM, CMDB, ITSM.

### Recherche SIEM

- Splunk Cloud : [SPL PR-004](../../05-SIEM-Cloud/Splunk-Cloud/SPL-Queries/PR-004.spl).
- Google SecOps : [YARA-L PR-004](../../05-SIEM-Cloud/Google-Chronicle/YARA-L-Rules/PR-004.yaral).
- Splunk Enterprise : [SPL PR-004](../../06-SIEM-OnPremise/Splunk-Enterprise/SPL-Queries/PR-004.spl).
- Wazuh : [règles XML](../../06-SIEM-OnPremise/Wazuh/Rules/local_rules.xml), identifiant 110104.
- QRadar : [AQL PR-004](../../06-SIEM-OnPremise/IBM-QRadar/AQL-Queries/PR-004.aql).

## 3. Procédure opérationnelle

| Étape | Responsable proposé | Action et outil | Résultat / contrôle |
|---|---|---|---|
| 1 — Détection et triage | SOC N1 | Identifier acteur, bénéficiaire, rôle/groupe et portée ; vérifier contexte d’élévation. | Ticket horodaté, signal et source identifiés. |
| 2 — Investigation | SOC N2 + propriétaire | Comparer demande, approbation, durée et activité liée ; examiner autres changements de droits. | Hypothèses et preuves recoupées ; périmètre provisoire. |
| 3 — Confinement | Responsable incident + équipe habilitée | Proposer suspension de privilège ou révocation de session ; IAM valide l’impact et le mécanisme de retour arrière. | Autorisation, impact et retour arrière documentés. |
| 4 — Éradication / correction | Équipe technique habilitée | Retirer les droits injustifiés après accord, revoir comptes et délégations apparentées, corriger les règles de provisionnement. | Correctif vérifié, cause confirmée ou incertitude explicitée. |
| 5 — Reprise | Exploitation + métier | Contrôler le rôle effectif, l’expiration de l’accès et l’accès administratif de secours. | Contrôles techniques et validation métier. |
| 6 — Clôture et amélioration | Responsable incident / RSSI | Revoir la [fiche incident](fiche-incident.md), renseigner le résultat, les écarts et les actions d’amélioration. | Acceptation du risque résiduel et suivi attribué. |

Aucun outil de ce laboratoire ne réalise automatiquement les étapes 3 à 5. Les actions impactantes exigent l'autorisation de la personne habilitée ; en urgence suivre la procédure d'incident majeure approuvée.

## 4. Décisions et escalade

- **Faux positif possible :** Élévation PIM temporaire approuvée ; contrôler l’expiration avant clôture.
- **Escalade :** Élévation non approuvée sur domaine, cloud ou infrastructure critique : P1.
- **Clôture :** Rôles réconciliés avec le référentiel d’habilitation et contrôle indépendant terminé.

Si l’information est insuffisante, conserver le statut « suspicion / à investiguer », signaler les limites et attribuer le suivi. L'absence de nouvelle alerte ne prouve pas seule l'absence de compromission.

## 5. Preuves à préserver

Audit groupes/roles, ticket d’habilitation, durée, liste des changements et validation.

Dans un espace de preuve autorisé : conserver la provenance, l’heure UTC, le collecteur, le chemin ou identifiant, l’empreinte si calculable et les transferts. Minimiser les données personnelles et ne pas publier de secrets. Utiliser le [registre de preuves](evidence-register.csv).

## 6. Exercice et validation

- Cas positif : simuler le déclencheur ci-dessus ; noter le triage et les rôles sollicités.
- Cas négatif : jouer le scénario bénin ; vérifier qu’aucune mesure disruptive n’est proposée sans justification.
- Vérifier les critères de clôture et documenter les points non démontrés.
- Pour les cas PR-001 à PR-008, le [rapport synthétique](../../12-pinkred-SIEM-Simulator/reports/sample-report.json) fournit les identifiants des événements, pas les résultats de remédiation.

Référence générale : [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Ce playbook original n’est ni une procédure validée en production ni une attestation de conformité.

---
Brand: pinkred · Redha Ferdi · 2026
