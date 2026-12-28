# pinkred Cybersecurity — Governance, Architecture & Reference Controls V2.2

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM*
<!-- pinkred:identity:end -->

![Emblème pinkred](assets/pinkred.webp)

**Redha Ferdi · Infrastructure IT · Cybersecurity · SOC · Governance**

## Cycle de traitement d'un incident
Voici le lien opérationnel entre le SIEM, le SOC, les playbooks et la gouvernance RSSI !

| Phase | Étape | Actions opérationnelles | Outils et livrables |
|:---:|---|---|---|
| ⚪ **01** | **Préparation** | Définir les procédures, les responsabilités et l'escalade | Playbooks, PSSI, RACI |
| 🔵 **02** | **Détection et analyse** | Qualifier les alertes et déterminer leur impact | SIEM, EDR, logs |
| 🟠 **03** | **Confinement** | Isoler les systèmes compromis et limiter la propagation | EDR, firewall, NAC |
| 🔴 **04** | **Éradication** | Éliminer la menace et corriger les vulnérabilités | EDR, antivirus, patch management |
| 🟢 **05** | **Récupération** | Restaurer les systèmes et vérifier les services | Backup, PRA, supervision |
| 🟣 **06** | **Post-incident** | Documenter l'incident et améliorer les procédures | RETEX, rapports, KPI |

## Rôle/Différence des composants de cybersécurité

| Composant | Rôle opérationnel | Finalité |
|---|---|---|
| 🔵 **SIEM** | Collecter, corréler, détecter et alerter | Détection |
| 🛡️ **SOC** | Qualifier, investiguer et traiter | Surveillance et défense |
| 📋 **Playbook** | Standardiser la réponse opérationnelle | Gestion des incidents |
| ⚙️ **SOAR** | Orchestrer et automatiser les actions | Efficacité opérationnelle |
| 👤 **RSSI** | Piloter les risques et les décisions | Gouvernance |
| 🔄 **RETEX** | Améliorer continuellement les dispositifs | Maturité cyber |

**pinkred Security & SOC Lab — Redha Ferdi**


Référentiel de sécurité et démonstrateur défensif reproductible sur données synthétiques. Les travaux V1 sont migrés et conservés. Les exemples éditeurs ne constituent pas des installations effectives.

## Périmètre et écosystème pinkred

Ce dépôt est la **source de référence** : gouvernance, audit, risques, architectures SIEM, règles PR et playbooks PB. Le simulateur PR et son dashboard servent de démonstrateurs de référence. Les investigations opérationnelles et les exercices coordonnés résident dans [Cybersecurity-Lab](https://github.com/redha-ferdi/Cybersecurity-Lab) ; les tests HTTP isolés dans [Pentest-Lab](https://github.com/redha-ferdi/Pentest-Lab).

[Contrat Purple Team et liens vers les 12 exercices](16-pinkred-Purple-Team-Reference/README.md). Aucun scénario d'attaque ni outil offensif supplémentaire n'est installé ici.

## Explorer les 15 domaines de référence

| Projet | Contenu |
|---|---|
| [01-Security-Fundamentals](01-Security-Fundamentals/) | CIA, contrôles, Zero Trust et défense en profondeur |
| [02-Governance-Frameworks](02-Governance-Frameworks/) | CISSP (8 domaines), NIST CSF 2.0, NIST RMF, SP 800-53, ISO et PSSI |
| [03-Audit-Compliance](03-Audit-Compliance/) | Audit Botium Toys conservé, checklist et restitution |
| [04-Risk-Management](04-Risk-Management/) | EBIOS RM, registre, évaluation et traitement |
| [05-SIEM-Cloud](05-SIEM-Cloud/) | Splunk Cloud et Google Chronicle / SecOps |
| [06-SIEM-OnPremise](06-SIEM-OnPremise/) | Splunk Enterprise, Wazuh et IBM QRadar |
| [07-SOC-Operations](07-SOC-Operations/) | Triage, investigation, hunting, niveaux SOC et KPI |
| [08-Detection-Engineering](08-Detection-Engineering/) | ATT&CK, Sigma et sources de télémétrie |
| [09-Incident-Response](09-Incident-Response/) | 15 playbooks opérationnels, outils prescrits et crise |
| [10-Security-Architecture](10-Security-Architecture/) | Cloud, on-prem, hybride, HA, PRA, rétention, TCO |
| [11-Security-Automation](11-Security-Automation/) | Python et PowerShell local |
| [12-pinkred-SIEM-Simulator](12-pinkred-SIEM-Simulator/) | Moteur Python de simulation |
| [13-pinkred-SOC-Dashboard](13-pinkred-SOC-Dashboard/) | Dashboard HTML local interactif |
| [14-Security-Awareness](14-Security-Awareness/) | Sensibilisation |
| [15-Framework-Mapping](15-Framework-Mapping/) | Correspondances et comparaison SIEM |

## Cinq plateformes SIEM

| Plateforme | Mode | Règles |
|---|---|---|
| [Splunk Cloud](05-SIEM-Cloud/Splunk-Cloud/) | Cloud | SPL |
| [Google Chronicle / SecOps](05-SIEM-Cloud/Google-Chronicle/) | Cloud | UDM / YARA-L |
| [Splunk Enterprise](06-SIEM-OnPremise/Splunk-Enterprise/) | On-premise | SPL |
| [Wazuh](06-SIEM-OnPremise/Wazuh/) | On-premise | XML |
| [IBM QRadar](06-SIEM-OnPremise/IBM-QRadar/) | On-premise | AQL / CRE |

## Playbooks opérationnels SOC

[Catalogue des 15 playbooks](09-Incident-Response/Playbooks/README.md) : 8 reliés aux alertes synthétiques PR-001 à PR-008, 7 supplémentaires sur table. Chaque procédure définit déclencheur, outils, rôles, décisions, preuves et clôture. [Exemple de triage](09-Incident-Response/Playbooks/example-PR-001.md). Approche inspirée de [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final).

## Architecture logique

```mermaid
flowchart LR
 A[Corpus synthétique commun] --> B[Validation et normalisation]
 B --> C[Simulateur Python]
 B -. mapping .-> D[Splunk Cloud]
 B -. mapping .-> E[Google SecOps]
 B -. mapping .-> F[Splunk Enterprise]
 B -. mapping .-> G[Wazuh]
 B -. mapping .-> H[QRadar]
 C --> I[Dashboard local]
 I --> J[Revue humaine]
```
Les cinq destinations sont des alternatives étudiées, pas des intégrations actives.

## Démarrage rapide
Python 3.10+, bibliothèque standard uniquement. Depuis la racine :
```bash
python 12-pinkred-SIEM-Simulator/src/pinkred_siem.py
python 13-pinkred-SOC-Dashboard/src/build_dashboard.py
python -m unittest discover -s tests -v
```
Ouvrir le fichier [dashboard.html](13-pinkred-SOC-Dashboard/dashboard.html) dans un navigateur local (télécharger depuis GitHub plutôt que compter sur le rendu GitHub). Le rapport [JSON](12-pinkred-SIEM-Simulator/reports/sample-report.json) contient 100 événements fictifs, 8 alertes dont 3 élevées ; aucun incident réel ni SLA calculé. Les vues sont filtrables par source, gravité et texte ; détails des preuves et export JSON.

Les sept signaux simples sont préclassés dans le scénario. La corrélation des échecs est effectuée sur une fenêtre fixe UTC de 5 min ; les produits utilisant une fenêtre glissante peuvent différer. Les requêtes éditeurs, le mapping UDM et les fragments XML sont des exemples non exécutés nativement ; la validation locale porte sur le moteur, la structure des exemples et la génération HTML.

## Validation locale de la base V2.1
34 tests Python réussis (moteur, données, structures de règles, rendu HTML, outils V1). Test JavaScript de contrat DOM : filtres, preuves et export ; il utilise un DOM simulé, pas un vrai navigateur. Vérifier les exécutions actuelles dans Actions sur GitHub ; les tests locaux ne prouvent pas le fonctionnement des SIEM éditeurs.

## Tree complet des dossiers

```text
Cybersecurity/
├── 01-Security-Fundamentals/
│   ├── CIA-Triad/
│   ├── Defense-in-Depth/
│   ├── Security-Controls/
│   └── Zero-Trust/
├── 02-Governance-Frameworks/
│   ├── CISSP/
│   │   ├── D01-Security-Risk-Management/
│   │   ├── D02-Asset-Security/
│   │   ├── D03-Security-Architecture/
│   │   ├── D04-Network-Security/
│   │   ├── D05-IAM/
│   │   ├── D06-Assessment-Testing/
│   │   ├── D07-Security-Operations/
│   │   └── D08-Software-Security/
│   ├── ISO-27001-27002/
│   ├── NIST-CSF-2.0/
│   │   ├── Detect/
│   │   ├── Govern/
│   │   ├── Identify/
│   │   ├── Protect/
│   │   ├── Recover/
│   │   └── Respond/
│   ├── NIST-RMF/
│   │   ├── Assess/
│   │   ├── Authorize/
│   │   ├── Categorize/
│   │   ├── Implement/
│   │   ├── Monitor/
│   │   ├── Prepare/
│   │   └── Select/
│   ├── NIST-SP-800-53/
│   └── PSSI/
├── 03-Audit-Compliance/
│   ├── Audit-Reports/
│   ├── Botium-Toys/
│   ├── Compliance-Checklist/
│   └── Internal-Security-Audit/
├── 04-Risk-Management/
│   ├── EBIOS-RM/
│   ├── Risk-Assessment/
│   ├── Risk-Register/
│   └── Risk-Treatment-Plan/
├── 05-SIEM-Cloud/
│   ├── Google-Chronicle/
│   │   ├── Architecture/
│   │   ├── Dashboards/
│   │   ├── UDM/
│   │   ├── Use-Cases/
│   │   └── YARA-L-Rules/
│   └── Splunk-Cloud/
│       ├── Architecture/
│       ├── Configuration/
│       ├── Dashboards/
│       ├── SPL-Queries/
│       └── Use-Cases/
├── 06-SIEM-OnPremise/
│   ├── IBM-QRadar/
│   │   ├── AQL-Queries/
│   │   ├── Architecture/
│   │   ├── CRE-Rules/
│   │   ├── DSM/
│   │   ├── Installation/
│   │   ├── Log-Sources/
│   │   └── Offenses/
│   ├── Splunk-Enterprise/
│   │   ├── Architecture/
│   │   ├── Configuration/
│   │   ├── Dashboards/
│   │   ├── Forwarders/
│   │   ├── Installation/
│   │   └── SPL-Queries/
│   └── Wazuh/
│       ├── Agents/
│       ├── Architecture/
│       ├── Dashboards/
│       ├── Decoders/
│       ├── Installation/
│       └── Rules/
├── 07-SOC-Operations/
│   ├── Alert-Triage/
│   ├── Investigation/
│   ├── SOC-Level-1/
│   ├── SOC-Level-2/
│   ├── SOC-Level-3/
│   ├── SOC-Metrics-KPI/
│   └── Threat-Hunting/
├── 08-Detection-Engineering/
│   ├── Active-Directory/
│   ├── EDR-XDR/
│   ├── Firewall-VPN/
│   ├── Linux-Logs/
│   ├── MITRE-ATTACK/
│   ├── Sigma-Rules/
│   └── Windows-Events/
├── 09-Incident-Response/
│   ├── Account-Compromise/
│   ├── Crisis-Management/
│   ├── Data-Breach/
│   ├── Phishing/
│   ├── Playbooks/
│   └── Ransomware/
├── 10-Security-Architecture/
│   ├── Disaster-Recovery/
│   ├── High-Availability/
│   ├── Hybrid-SOC/
│   ├── Log-Retention/
│   ├── SIEM-Cloud-Architecture/
│   ├── SIEM-OnPremise-Architecture/
│   └── Sizing-TCO/
├── 11-Security-Automation/
│   ├── File-Integrity/
│   ├── Log-Analysis/
│   ├── PowerShell/
│   ├── Python/
│   └── Reporting/
├── 12-pinkred-SIEM-Simulator/
│   ├── datasets/
│   ├── detection-rules/
│   ├── reports/
│   └── src/
├── 13-pinkred-SOC-Dashboard/
│   ├── src/
│   ├── static/
│   └── templates/
├── 14-Security-Awareness/
│   ├── Phishing/
│   ├── Security-Best-Practices/
│   └── Social-Engineering/
├── 15-Framework-Mapping/
├── 16-pinkred-Purple-Team-Reference/
├── assets/
├── docs/
└── tests/
+ .github/workflows/tests.yml
```

[Inventaire fichiers](TREE.md) · [Guide de migration V1](MIGRATION.md) · [Mise à jour V2.1](UPDATE-V2.1.md).

## Confidentialité et transparence
Les données et audits sont des exercices fictifs, sans accès à un SI réel. Validation nécessaire avant tout usage opérationnel. CISSP est étudié, pas revendiqué comme certification. Aucun droit de rediffusion particulier n’est déclaré pour les travaux ; conserver les mentions tierces et choisir une licence si souhaité. La présence d'un dossier ou d'une correspondance ne démontre ni certification ni conformité.

Brand: **pinkred** · Redha Ferdi · [GitHub](https://github.com/redha-ferdi) · [Portfolio](https://redha-ferdi.github.io)

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi — Infrastructure & Operations / IT Architecture / Cybersecurity**

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
