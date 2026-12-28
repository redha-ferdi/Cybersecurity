# Catalogue des playbooks SOC

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Gestion d’incidents, playbooks et résilience / Playbooks*
<!-- pinkred:identity:end -->

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

Un playbook opérationnel décrit **les actions standardisées, les outils prescrits, les rôles, les décisions et les preuves** face à une catégorie d'incident. Il complète la règle de détection ; il ne remplace ni l'analyse humaine ni l'autorisation de changement.

## Catalogue — 15 playbooks

| Incident / playbook | Signal simulé associé | Priorité initiale indicative |
|---|---|---|
| [PB-001 — Échecs d’authentification répétés](PB-001-Repeated-Login-Failures.md) | PR-001 | P3 |
| [PB-002 — Connexion suspecte](PB-002-Suspicious-Login.md) | PR-002 | P2 |
| [PB-003 — Création de compte non autorisée](PB-003-Unauthorized-Account-Creation.md) | PR-003 | P2 |
| [PB-004 — Modification de privilèges sensibles](PB-004-Privilege-Escalation.md) | PR-004 | P2 |
| [PB-005 — Alerte PowerShell](PB-005-PowerShell-Alert.md) | PR-005 | P2 |
| [PB-006 — Effacement ou altération de journaux](PB-006-Log-Tampering.md) | PR-006 | P2 |
| [PB-007 — Activité DNS suspecte](PB-007-DNS-Alert.md) | PR-007 | P2 |
| [PB-008 — Malware / alerte EDR](PB-008-Malware-EDR.md) | PR-008 | P2 |
| [PB-009 — Phishing / hameçonnage](PB-009-Phishing.md) | Sur table | P2 |
| [PB-010 — Ransomware](PB-010-Ransomware.md) | Sur table | P1 |
| [PB-011 — Fuite de données / exfiltration présumée](PB-011-Data-Breach.md) | Sur table | P1 |
| [PB-012 — DDoS / indisponibilité réseau](PB-012-DDoS.md) | Sur table | P1 |
| [PB-013 — Perte de collecte SIEM](PB-013-SIEM-Collection-Outage.md) | Sur table | P2 |
| [PB-014 — Vulnérabilité critique](PB-014-Critical-Vulnerability.md) | Sur table | P2 |
| [PB-015 — Perte ou vol d’un équipement](PB-015-Lost-Device.md) | Sur table | P2 |

## Démarche commune

```mermaid
flowchart TD
 A[Signal ou déclaration] --> B[SOC N1 : triage]
 B --> C[SOC N2 : investigation]
 C --> D{Incident confirmé ou risque crédible}
 D -->|Non| E[Documenter et réévaluer]
 D -->|Oui| F[Responsable incident : validation]
 F --> G[Équipe habilitée : confinement et correction]
 G --> H[Exploitation et métier : reprise]
 H --> I[Clôture et amélioration]
 E --> I
```

Le NIST SP 800-61 Rev. 3 est articulé avec le NIST CSF 2.0 : Govern, Identify et Protect soutiennent la préparation ; Detect, Respond et Recover structurent la gestion des incidents, avec amélioration continue. Les étapes ci-dessus sont un workflow pédagogique de laboratoire, pas une reproduction normative.

## Outils et modèles communs

- [Matrice outils et rôles](tools-and-roles.md) : choisir la source adaptée.
- [Priorités et RACI](severity-and-raci.md) : critères d'escalade et responsabilités.
- [Fiche incident](fiche-incident.md) : document historique conservé.
- [Registre de preuves](evidence-register.csv) : trame vide avec champs de traçabilité.
- [Modèle de chronologie](timeline.csv) : trame vide ; ne pas mettre de données réelles dans GitHub.
- [Exemple reproductible PR-001](example-PR-001.md).
- [Catalogue machine-readable](catalog.json) : correspondance signal ↔ playbook.

## Référence

[NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) (avril 2025). Les procédures sont originales et doivent être validées, adaptées et exercées avant emploi réel. Les 8 signaux du corpus sont couverts ; les 7 autres scénarios sont des exercices sur table. Aucune action automatique.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
