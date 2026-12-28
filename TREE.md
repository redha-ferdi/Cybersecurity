# Inventaire — pinkred · Redha Ferdi

Arborescence de la base connue avec cette mise à jour ; les fichiers personnalisés locaux peuvent s’y ajouter.

```text
Cybersecurity/
├── .github/
│   └── workflows/
│       └── tests.yml
├── 01-Security-Fundamentals/
│   ├── CIA-Triad/
│   │   └── README.md
│   ├── Defense-in-Depth/
│   │   └── README.md
│   ├── Security-Controls/
│   │   ├── hardening.md
│   │   └── README.md
│   ├── Zero-Trust/
│   │   └── README.md
│   └── README.md
├── 02-Governance-Frameworks/
│   ├── CISSP/
│   │   ├── D01-Security-Risk-Management/
│   │   │   └── README.md
│   │   ├── D02-Asset-Security/
│   │   │   └── README.md
│   │   ├── D03-Security-Architecture/
│   │   │   └── README.md
│   │   ├── D04-Network-Security/
│   │   │   └── README.md
│   │   ├── D05-IAM/
│   │   │   └── README.md
│   │   ├── D06-Assessment-Testing/
│   │   │   └── README.md
│   │   ├── D07-Security-Operations/
│   │   │   └── README.md
│   │   ├── D08-Software-Security/
│   │   │   └── README.md
│   │   └── README.md
│   ├── ISO-27001-27002/
│   │   └── README.md
│   ├── NIST-CSF-2.0/
│   │   ├── Detect/
│   │   │   └── README.md
│   │   ├── Govern/
│   │   │   └── README.md
│   │   ├── Identify/
│   │   │   └── README.md
│   │   ├── Protect/
│   │   │   └── README.md
│   │   ├── Recover/
│   │   │   └── README.md
│   │   ├── Respond/
│   │   │   └── README.md
│   │   ├── original-csf.md
│   │   ├── profile.csv
│   │   └── README.md
│   ├── NIST-RMF/
│   │   ├── Assess/
│   │   │   └── README.md
│   │   ├── Authorize/
│   │   │   └── README.md
│   │   ├── Categorize/
│   │   │   └── README.md
│   │   ├── Implement/
│   │   │   └── README.md
│   │   ├── Monitor/
│   │   │   └── README.md
│   │   ├── Prepare/
│   │   │   └── README.md
│   │   ├── Select/
│   │   │   └── README.md
│   │   ├── authorization-example.md
│   │   └── README.md
│   ├── NIST-SP-800-53/
│   │   └── README.md
│   ├── PSSI/
│   │   ├── pssi.md
│   │   └── README.md
│   ├── README.md
│   └── referentiels.md
├── 03-Audit-Compliance/
│   ├── Audit-Reports/
│   │   └── README.md
│   ├── Botium-Toys/
│   │   ├── README.md
│   │   └── Redha_Ferdi_Audit_Cybersecurite_Botium_Toys.pdf
│   ├── Compliance-Checklist/
│   │   └── README.md
│   ├── Internal-Security-Audit/
│   │   ├── grille-audit.md
│   │   └── README.md
│   └── README.md
├── 04-Risk-Management/
│   ├── EBIOS-RM/
│   │   ├── atelier-ebios.md
│   │   └── README.md
│   ├── Risk-Assessment/
│   │   └── README.md
│   ├── Risk-Register/
│   │   ├── README.md
│   │   └── registre-risques.md
│   ├── Risk-Treatment-Plan/
│   │   └── README.md
│   └── README.md
├── 05-SIEM-Cloud/
│   ├── Google-Chronicle/
│   │   ├── Architecture/
│   │   │   └── architecture.md
│   │   ├── Dashboards/
│   │   │   └── README.md
│   │   ├── UDM/
│   │   │   ├── README.md
│   │   │   └── udm-events.jsonl
│   │   ├── Use-Cases/
│   │   │   └── README.md
│   │   ├── YARA-L-Rules/
│   │   │   ├── PR-001.yaral
│   │   │   ├── PR-002.yaral
│   │   │   ├── PR-003.yaral
│   │   │   ├── PR-004.yaral
│   │   │   ├── PR-005.yaral
│   │   │   ├── PR-006.yaral
│   │   │   ├── PR-007.yaral
│   │   │   ├── PR-008.yaral
│   │   │   └── README.md
│   │   └── README.md
│   ├── Splunk-Cloud/
│   │   ├── Architecture/
│   │   │   └── architecture.md
│   │   ├── Configuration/
│   │   │   └── README.md
│   │   ├── Dashboards/
│   │   │   ├── README.md
│   │   │   └── volume.spl
│   │   ├── SPL-Queries/
│   │   │   ├── PR-001.spl
│   │   │   ├── PR-002.spl
│   │   │   ├── PR-003.spl
│   │   │   ├── PR-004.spl
│   │   │   ├── PR-005.spl
│   │   │   ├── PR-006.spl
│   │   │   ├── PR-007.spl
│   │   │   ├── PR-008.spl
│   │   │   └── README.md
│   │   ├── Use-Cases/
│   │   │   └── README.md
│   │   └── README.md
│   └── README.md
├── 06-SIEM-OnPremise/
│   ├── IBM-QRadar/
│   │   ├── AQL-Queries/
│   │   │   ├── PR-001.aql
│   │   │   ├── PR-002.aql
│   │   │   ├── PR-003.aql
│   │   │   ├── PR-004.aql
│   │   │   ├── PR-005.aql
│   │   │   ├── PR-006.aql
│   │   │   ├── PR-007.aql
│   │   │   ├── PR-008.aql
│   │   │   └── README.md
│   │   ├── Architecture/
│   │   │   └── architecture.md
│   │   ├── CRE-Rules/
│   │   │   └── README.md
│   │   ├── DSM/
│   │   │   └── README.md
│   │   ├── Installation/
│   │   │   └── README.md
│   │   ├── Log-Sources/
│   │   │   └── README.md
│   │   ├── Offenses/
│   │   │   └── README.md
│   │   └── README.md
│   ├── Splunk-Enterprise/
│   │   ├── Architecture/
│   │   │   └── architecture.md
│   │   ├── Configuration/
│   │   │   └── README.md
│   │   ├── Dashboards/
│   │   │   ├── README.md
│   │   │   └── volume.spl
│   │   ├── Forwarders/
│   │   │   └── README.md
│   │   ├── Installation/
│   │   │   └── README.md
│   │   ├── SPL-Queries/
│   │   │   ├── PR-001.spl
│   │   │   ├── PR-002.spl
│   │   │   ├── PR-003.spl
│   │   │   ├── PR-004.spl
│   │   │   ├── PR-005.spl
│   │   │   ├── PR-006.spl
│   │   │   ├── PR-007.spl
│   │   │   ├── PR-008.spl
│   │   │   └── README.md
│   │   └── README.md
│   ├── Wazuh/
│   │   ├── Agents/
│   │   │   ├── localfile-snippet.xml
│   │   │   └── README.md
│   │   ├── Architecture/
│   │   │   └── architecture.md
│   │   ├── Dashboards/
│   │   │   └── README.md
│   │   ├── Decoders/
│   │   │   ├── README.md
│   │   │   └── wazuh-events.jsonl
│   │   ├── Installation/
│   │   │   └── README.md
│   │   ├── Rules/
│   │   │   ├── local_rules.xml
│   │   │   └── README.md
│   │   └── README.md
│   └── README.md
├── 07-SOC-Operations/
│   ├── Alert-Triage/
│   │   └── README.md
│   ├── Investigation/
│   │   └── README.md
│   ├── SOC-Level-1/
│   │   └── README.md
│   ├── SOC-Level-2/
│   │   └── README.md
│   ├── SOC-Level-3/
│   │   └── README.md
│   ├── SOC-Metrics-KPI/
│   │   └── README.md
│   ├── Threat-Hunting/
│   │   └── README.md
│   └── README.md
├── 08-Detection-Engineering/
│   ├── Active-Directory/
│   │   └── README.md
│   ├── EDR-XDR/
│   │   └── README.md
│   ├── Firewall-VPN/
│   │   └── README.md
│   ├── Linux-Logs/
│   │   └── README.md
│   ├── MITRE-ATTACK/
│   │   └── README.md
│   ├── Sigma-Rules/
│   │   ├── pinkred-privilege.yml
│   │   └── README.md
│   ├── Windows-Events/
│   │   └── README.md
│   └── README.md
├── 09-Incident-Response/
│   ├── Account-Compromise/
│   │   └── README.md
│   ├── Crisis-Management/
│   │   └── README.md
│   ├── Data-Breach/
│   │   └── README.md
│   ├── Phishing/
│   │   └── playbook.md
│   ├── Playbooks/
│   │   ├── catalog.json
│   │   ├── evidence-register.csv
│   │   ├── example-PR-001.md
│   │   ├── fiche-incident.md
│   │   ├── PB-001-Repeated-Login-Failures.md
│   │   ├── PB-002-Suspicious-Login.md
│   │   ├── PB-003-Unauthorized-Account-Creation.md
│   │   ├── PB-004-Privilege-Escalation.md
│   │   ├── PB-005-PowerShell-Alert.md
│   │   ├── PB-006-Log-Tampering.md
│   │   ├── PB-007-DNS-Alert.md
│   │   ├── PB-008-Malware-EDR.md
│   │   ├── PB-009-Phishing.md
│   │   ├── PB-010-Ransomware.md
│   │   ├── PB-011-Data-Breach.md
│   │   ├── PB-012-DDoS.md
│   │   ├── PB-013-SIEM-Collection-Outage.md
│   │   ├── PB-014-Critical-Vulnerability.md
│   │   ├── PB-015-Lost-Device.md
│   │   ├── README.md
│   │   ├── severity-and-raci.md
│   │   ├── timeline.csv
│   │   └── tools-and-roles.md
│   ├── Ransomware/
│   │   └── playbook.md
│   └── README.md
├── 10-Security-Architecture/
│   ├── Disaster-Recovery/
│   │   └── README.md
│   ├── High-Availability/
│   │   └── README.md
│   ├── Hybrid-SOC/
│   │   └── README.md
│   ├── Log-Retention/
│   │   └── README.md
│   ├── SIEM-Cloud-Architecture/
│   │   └── README.md
│   ├── SIEM-OnPremise-Architecture/
│   │   └── README.md
│   ├── Sizing-TCO/
│   │   └── README.md
│   └── README.md
├── 11-Security-Automation/
│   ├── File-Integrity/
│   │   └── README.md
│   ├── Log-Analysis/
│   │   └── README.md
│   ├── PowerShell/
│   │   ├── Measure-LabEvents.ps1
│   │   └── README.md
│   ├── Python/
│   │   ├── analyze_auth.py
│   │   ├── file_integrity.py
│   │   └── README.md
│   ├── Reporting/
│   │   └── README.md
│   ├── legacy-tools.md
│   └── README.md
├── 12-pinkred-SIEM-Simulator/
│   ├── datasets/
│   │   ├── events.csv
│   │   ├── events.jsonl
│   │   ├── expected.json
│   │   ├── legacy-auth.csv
│   │   └── README.md
│   ├── detection-rules/
│   │   ├── catalog.json
│   │   └── README.md
│   ├── reports/
│   │   └── sample-report.json
│   ├── src/
│   │   └── pinkred_siem.py
│   ├── legacy-lab.md
│   └── README.md
├── 13-pinkred-SOC-Dashboard/
│   ├── src/
│   │   └── build_dashboard.py
│   ├── static/
│   │   ├── app.js
│   │   └── style.css
│   ├── templates/
│   │   └── dashboard.html
│   ├── dashboard.html
│   └── README.md
├── 14-Security-Awareness/
│   ├── Phishing/
│   │   └── memo.md
│   ├── Security-Best-Practices/
│   │   └── README.md
│   ├── Social-Engineering/
│   │   └── README.md
│   └── README.md
├── 15-Framework-Mapping/
│   ├── CISSP-NIST-CSF.md
│   ├── NIST-CSF-RMF.md
│   ├── NIST-MITRE-ATTACK.md
│   ├── README.md
│   ├── SIEM-Comparison.md
│   └── SIEM-Security-Controls.md
├── 16-pinkred-Purple-Team-Reference/
│   └── README.md
├── assets/
│   └── pinkred.webp
├── docs/
│   └── V1-README.md
├── tests/
│   ├── test_dashboard.js
│   ├── test_legacy_tools.py
│   ├── test_playbooks.py
│   ├── test_simulator.py
│   └── test_vendor_examples.py
├── .gitignore
├── MIGRATION.md
├── README.md
├── TREE.md
└── UPDATE-V2.1.md
```
