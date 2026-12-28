# PB-012 — DDoS / indisponibilité réseau

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Champ | Valeur |
|---|---|
| Version | 1.0 — pédagogique |
| Priorité initiale indicative | P1 (réévaluer selon impact) |
| Déclencheur | Saturation et dégradation de service pouvant correspondre à un déni de service. |
| Propriétaire de procédure | Responsable SOC / RSSI (rôle proposé) |
| Correspondance laboratoire | Aucune règle dédiée |

## 1. Périmètre et prérequis

Exercice sur table uniquement. Le scénario n’a pas de signal dédié dans le corpus V2.1 ; aucune détection ni remédiation testée.

Préparer un ticket, les accès de lecture approuvés, le propriétaire de l’actif, l’inventaire, la politique de conservation et les procédures de changement. Ne pas utiliser de données réelles dans le dépôt public.

## 2. Outils prescrits

Supervision, flux réseau, firewall/WAF, SIEM, opérateur, ITSM.

### Recherche SIEM

Pas de règle dédiée dans le moteur V2.1. Utiliser les journaux du SIEM et de l’outil primaire selon mappings validés localement ; ne pas supposer que le simulateur détecte ce cas.

## 3. Procédure opérationnelle

| Étape | Responsable proposé | Action et outil | Résultat / contrôle |
|---|---|---|---|
| 1 — Détection et triage | SOC N1 | Vérifier disponibilité, latence, erreurs, seuils et capacité ; identifier service et utilisateurs touchés. | Ticket horodaté, signal et source identifiés. |
| 2 — Investigation | SOC N2 + propriétaire | Comparer trafic à la baseline, changements planifiés, panne applicative et télémétrie réseau ; coordonner avec opérateur. | Hypothèses et preuves recoupées ; périmètre provisoire. |
| 3 — Confinement | Responsable incident + équipe habilitée | Demander activation des protections convenues (filtrage, service anti-DDoS) par équipe réseau/opérateur ; éviter blocage indiscriminé. | Autorisation, impact et retour arrière documentés. |
| 4 — Éradication / correction | Équipe technique habilitée | Faire ajuster protections et capacité selon cause et accord métier ; examiner incidents secondaires sans générer de trafic de test non autorisé. | Correctif vérifié, cause confirmée ou incertitude explicitée. |
| 5 — Reprise | Exploitation + métier | Vérifier disponibilité et latence, accès normal et retrait des mesures temporaires approuvé. | Contrôles techniques et validation métier. |
| 6 — Clôture et amélioration | Responsable incident / RSSI | Revoir la [fiche incident](fiche-incident.md), renseigner le résultat, les écarts et les actions d’amélioration. | Acceptation du risque résiduel et suivi attribué. |

Aucun outil de ce laboratoire ne réalise automatiquement les étapes 3 à 5. Les actions impactantes exigent l'autorisation de la personne habilitée ; en urgence suivre la procédure d'incident majeure approuvée.

## 4. Décisions et escalade

- **Faux positif possible :** Pic d’activité légitime ou incident de capacité : traiter comme incident d’exploitation.
- **Escalade :** Service critique indisponible, saturation persistante ou impact externe large : P1.
- **Clôture :** Service stabilisé et contrôles temporaires revus ; rapport réseau et métier validé.

Si l’information est insuffisante, conserver le statut « suspicion / à investiguer », signaler les limites et attribuer le suivi. L'absence de nouvelle alerte ne prouve pas seule l'absence de compromission.

## 5. Preuves à préserver

Graphiques supervision, flux agrégés, tickets opérateur, changements réseau et mesures avant/après.

Dans un espace de preuve autorisé : conserver la provenance, l’heure UTC, le collecteur, le chemin ou identifiant, l’empreinte si calculable et les transferts. Minimiser les données personnelles et ne pas publier de secrets. Utiliser le [registre de preuves](evidence-register.csv).

## 6. Exercice et validation

- Cas positif : simuler le déclencheur ci-dessus ; noter le triage et les rôles sollicités.
- Cas négatif : jouer le scénario bénin ; vérifier qu’aucune mesure disruptive n’est proposée sans justification.
- Vérifier les critères de clôture et documenter les points non démontrés.
- Pour les cas PR-001 à PR-008, le [rapport synthétique](../../12-pinkred-SIEM-Simulator/reports/sample-report.json) fournit les identifiants des événements, pas les résultats de remédiation.

Référence générale : [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Ce playbook original n’est ni une procédure validée en production ni une attestation de conformité.

---
Brand: pinkred · Redha Ferdi · 2026
