# Règles XML

**pinkred Security & SOC Lab — Redha Ferdi**

[local_rules.xml](local_rules.xml) est un fragment de règles, IDs 110100–110108 à vérifier avant import. PR-001 utilise frequency/timeframe et same_field : fenêtre glissante fondée sur le traitement, pas lab_bucket fixe. Rejouer avec un rythme contrôlé ; une lecture instantanée du fichier peut produire d’autres alertes. Vérifier les règles avec wazuh-logtest dans la version cible avant activation. [Syntaxe](https://documentation.wazuh.com/current/user-manual/ruleset/ruleset-xml-syntax/rules.html).

---
Brand: pinkred · Redha Ferdi · 2026
