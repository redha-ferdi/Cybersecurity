# Règles XML

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Architecture SIEM on-premise et collecte / Wazuh / Rules*
<!-- pinkred:identity:end -->

[local_rules.xml](local_rules.xml) est un fragment de règles, IDs 110100–110108 à vérifier avant import. PR-001 utilise frequency/timeframe et same_field : fenêtre glissante fondée sur le traitement, pas lab_bucket fixe. Rejouer avec un rythme contrôlé ; une lecture instantanée du fichier peut produire d’autres alertes. Vérifier les règles avec wazuh-logtest dans la version cible avant activation. [Syntaxe](https://documentation.wazuh.com/current/user-manual/ruleset/ruleset-xml-syntax/rules.html).

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
