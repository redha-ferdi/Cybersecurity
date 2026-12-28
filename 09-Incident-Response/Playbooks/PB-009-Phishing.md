# PB-009 — Phishing / hameçonnage

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Champ | Valeur |
|---|---|
| Version | 1.0 — pédagogique |
| Priorité initiale indicative | P2 (réévaluer selon impact) |
| Déclencheur | Message signalé ou alerte passerelle de messagerie. |
| Propriétaire de procédure | Responsable SOC / RSSI (rôle proposé) |
| Correspondance laboratoire | Aucune règle dédiée |

## 1. Périmètre et prérequis

Exercice sur table uniquement. Le scénario n’a pas de signal dédié dans le corpus V2.1 ; aucune détection ni remédiation testée.

Préparer un ticket, les accès de lecture approuvés, le propriétaire de l’actif, l’inventaire, la politique de conservation et les procédures de changement. Ne pas utiliser de données réelles dans le dépôt public.

## 2. Outils prescrits

Passerelle e-mail, messagerie, SIEM, IdP/MFA, EDR, ITSM.

### Recherche SIEM

Pas de règle dédiée dans le moteur V2.1. Utiliser les journaux du SIEM et de l’outil primaire selon mappings validés localement ; ne pas supposer que le simulateur détecte ce cas.

## 3. Procédure opérationnelle

| Étape | Responsable proposé | Action et outil | Résultat / contrôle |
|---|---|---|---|
| 1 — Détection et triage | SOC N1 | Collecter le message original via canal de signalement ; ne pas cliquer ni ouvrir les pièces jointes ; vérifier expéditeur et en-têtes. | Ticket horodaté, signal et source identifiés. |
| 2 — Investigation | SOC N2 + propriétaire | Rechercher autres destinataires et actions effectuées dans les journaux ; vérifier connexions et alertes EDR ; examiner URL/empreinte via outils approuvés sans les visiter. | Hypothèses et preuves recoupées ; périmètre provisoire. |
| 3 — Confinement | Responsable incident + équipe habilitée | Demander quarantaine des messages concernés et filtrage ciblé après accord messagerie ; si identifiants saisis, lancer le playbook connexion suspecte. | Autorisation, impact et retour arrière documentés. |
| 4 — Éradication / correction | Équipe technique habilitée | Traiter comptes/hôtes touchés selon décision IAM/EDR ; supprimer les messages en respectant conservation des preuves. | Correctif vérifié, cause confirmée ou incertitude explicitée. |
| 5 — Reprise | Exploitation + métier | Vérifier que la campagne est traitée, destinataires avertis selon politique et comptes rétablis. | Contrôles techniques et validation métier. |
| 6 — Clôture et amélioration | Responsable incident / RSSI | Revoir la [fiche incident](fiche-incident.md), renseigner le résultat, les écarts et les actions d’amélioration. | Acceptation du risque résiduel et suivi attribué. |

Aucun outil de ce laboratoire ne réalise automatiquement les étapes 3 à 5. Les actions impactantes exigent l'autorisation de la personne habilitée ; en urgence suivre la procédure d'incident majeure approuvée.

## 4. Décisions et escalade

- **Faux positif possible :** Message marketing autorisé ou exercice interne ; confirmer source avant classement.
- **Escalade :** Identifiants saisis, exécution de pièce jointe, compte sensible ou diffusion large : P1/P2 selon impact.
- **Clôture :** Campagne circonscrite, personnes concernées identifiées et état IAM/EDR vérifié.

Si l’information est insuffisante, conserver le statut « suspicion / à investiguer », signaler les limites et attribuer le suivi. L'absence de nouvelle alerte ne prouve pas seule l'absence de compromission.

## 5. Preuves à préserver

En-têtes et message original conservés, identifiants de messages, destinataires autorisés à documenter, résultats SIEM.

Dans un espace de preuve autorisé : conserver la provenance, l’heure UTC, le collecteur, le chemin ou identifiant, l’empreinte si calculable et les transferts. Minimiser les données personnelles et ne pas publier de secrets. Utiliser le [registre de preuves](evidence-register.csv).

## 6. Exercice et validation

- Cas positif : simuler le déclencheur ci-dessus ; noter le triage et les rôles sollicités.
- Cas négatif : jouer le scénario bénin ; vérifier qu’aucune mesure disruptive n’est proposée sans justification.
- Vérifier les critères de clôture et documenter les points non démontrés.
- Pour les cas PR-001 à PR-008, le [rapport synthétique](../../12-pinkred-SIEM-Simulator/reports/sample-report.json) fournit les identifiants des événements, pas les résultats de remédiation.

Référence générale : [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Ce playbook original n’est ni une procédure validée en production ni une attestation de conformité.

---
Brand: pinkred · Redha Ferdi · 2026
