# Règles YARA-L 2.0

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Architecture SIEM cloud et journalisation / Google Chronicle / YARA L Rules*
<!-- pinkred:identity:end -->

PR-001 utilise une fenêtre over 5m par compte et IP, qui peut recouvrir deux fenêtres fixes du moteur Python : le groupe lab-boundary peut produire une détection native alors que le moteur local l’ignore. Les autres cas sont des filtres de marqueurs. Tester dans Rules Editor avant activation.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
