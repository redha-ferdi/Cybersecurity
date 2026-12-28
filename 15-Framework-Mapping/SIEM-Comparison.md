# Comparaison SIEM

**pinkred Security & SOC Lab — Redha Ferdi**

| Plateforme | Mode étudié | Détection | Collecte | Charge d'exploitation |
|---|---|---|---|---|
| Splunk Cloud Platform | Cloud | SPL | Forwarders/import | Plateforme gérée, ingestion et droits à piloter |
| Google SecOps | Cloud | YARA-L / UDM | API/collecteurs | Normalisation et règles à piloter |
| Splunk Enterprise | Local | SPL | Forwarders | Infra, stockage, mise à jour |
| Wazuh | Local | XML | Agents/manager | Manager, indexer, dashboard |
| IBM QRadar | Local | AQL/CRE | DSM/collecteurs | Appliance ou VM selon offre, tuning et exploitation |

Comparer coût réel sur devis, rétention, EPS, résilience, compétences, souveraineté, intégrations, SLA et réversibilité. Aucune mesure comparative réelle effectuée. Splunk et QRadar AQL regroupent par lab_bucket ; Wazuh/Chronicle et CRE utilisent des fenêtres glissantes, dont la sémantique et le rejeu sont à vérifier. Les signaux de scénario servent à comparer les mappings, pas à évaluer un vrai taux de détection.

---
Brand: pinkred · Redha Ferdi · 2026
