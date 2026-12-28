# PB-011 — Fuite de données / exfiltration présumée

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Champ | Valeur |
|---|---|
| Version | 1.0 — pédagogique |
| Priorité initiale indicative | P1 (réévaluer selon impact) |
| Déclencheur | Alerte DLP, flux inhabituel ou déclaration de divulgation. |
| Propriétaire de procédure | Responsable SOC / RSSI (rôle proposé) |
| Correspondance laboratoire | Aucune règle dédiée |

## 1. Périmètre et prérequis

Exercice sur table uniquement. Le scénario n’a pas de signal dédié dans le corpus V2.1 ; aucune détection ni remédiation testée.

Préparer un ticket, les accès de lecture approuvés, le propriétaire de l’actif, l’inventaire, la politique de conservation et les procédures de changement. Ne pas utiliser de données réelles dans le dépôt public.

## 2. Outils prescrits

DLP, SIEM, proxy/firewall, journaux cloud/stockage, IAM, ITSM.

### Recherche SIEM

Pas de règle dédiée dans le moteur V2.1. Utiliser les journaux du SIEM et de l’outil primaire selon mappings validés localement ; ne pas supposer que le simulateur détecte ce cas.

## 3. Procédure opérationnelle

| Étape | Responsable proposé | Action et outil | Résultat / contrôle |
|---|---|---|---|
| 1 — Détection et triage | SOC N1 | Identifier données, destination, propriétaire, accès et fenêtre ; éviter de copier des données sensibles dans le ticket. | Ticket horodaté, signal et source identifiés. |
| 2 — Investigation | SOC N2 + propriétaire | Distinguer transfert autorisé de divulgation ; quantifier le périmètre avec données minimisées et vérifier traces d’accès. | Hypothèses et preuves recoupées ; périmètre provisoire. |
| 3 — Confinement | Responsable incident + équipe habilitée | Limiter accès ou partage ciblé après accord propriétaire/IAM/réseau ; préserver les preuves et ne pas détruire la source. | Autorisation, impact et retour arrière documentés. |
| 4 — Éradication / correction | Équipe technique habilitée | Corriger droits, partage et configuration ; rechercher les accès pertinents ; associer DPO/juridique pour évaluation et obligations éventuelles. | Correctif vérifié, cause confirmée ou incertitude explicitée. |
| 5 — Reprise | Exploitation + métier | Vérifier permissions corrigées, contrôle des flux et décisions de notification documentées par les responsables habilités. | Contrôles techniques et validation métier. |
| 6 — Clôture et amélioration | Responsable incident / RSSI | Revoir la [fiche incident](fiche-incident.md), renseigner le résultat, les écarts et les actions d’amélioration. | Acceptation du risque résiduel et suivi attribué. |

Aucun outil de ce laboratoire ne réalise automatiquement les étapes 3 à 5. Les actions impactantes exigent l'autorisation de la personne habilitée ; en urgence suivre la procédure d'incident majeure approuvée.

## 4. Décisions et escalade

- **Faux positif possible :** Export métier autorisé ; confirmer destination et base d’autorisation avant clôture.
- **Escalade :** Données sensibles, fuite active ou périmètre large : cellule crise et DPO/juridique immédiatement.
- **Clôture :** Étendue et catégories documentées, accès sécurisés, décisions réglementaires tracées par personnes compétentes.

Si l’information est insuffisante, conserver le statut « suspicion / à investiguer », signaler les limites et attribuer le suivi. L'absence de nouvelle alerte ne prouve pas seule l'absence de compromission.

## 5. Preuves à préserver

Journaux DLP/accès, volumes et catégories minimisés, identifiants de fichiers plutôt que contenus, décisions.

Dans un espace de preuve autorisé : conserver la provenance, l’heure UTC, le collecteur, le chemin ou identifiant, l’empreinte si calculable et les transferts. Minimiser les données personnelles et ne pas publier de secrets. Utiliser le [registre de preuves](evidence-register.csv).

## 6. Exercice et validation

- Cas positif : simuler le déclencheur ci-dessus ; noter le triage et les rôles sollicités.
- Cas négatif : jouer le scénario bénin ; vérifier qu’aucune mesure disruptive n’est proposée sans justification.
- Vérifier les critères de clôture et documenter les points non démontrés.
- Pour les cas PR-001 à PR-008, le [rapport synthétique](../../12-pinkred-SIEM-Simulator/reports/sample-report.json) fournit les identifiants des événements, pas les résultats de remédiation.

Référence générale : [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Ce playbook original n’est ni une procédure validée en production ni une attestation de conformité.

---
Brand: pinkred · Redha Ferdi · 2026
