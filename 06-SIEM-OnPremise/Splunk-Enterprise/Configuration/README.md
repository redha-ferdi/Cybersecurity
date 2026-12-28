# Mapping Splunk

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Architecture SIEM on-premise et collecte / Splunk Enterprise / Configuration*
<!-- pinkred:identity:end -->

Créer un index isolé nommé pinkred_lab et un sourcetype pinkred:json (si droits). Importer events.jsonl avec une ligne par événement ; configurer timestamp UTC à partir de timestamp. Sélectionner la fenêtre historique du corpus ou All time dans l’espace de test. Vérifier spath, 100 événements uniques et champs event_id, lab_bucket, user, source_ip, event_type, signal. Ne jamais importer sur une instance non autorisée.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
