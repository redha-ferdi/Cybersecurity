# Mapping Splunk

**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Architecture SIEM on-premise et collecte / Splunk Enterprise / Configuration*

Créer un index isolé nommé pinkred_lab et un sourcetype pinkred:json (si droits). Importer events.jsonl avec une ligne par événement ; configurer timestamp UTC à partir de timestamp. Sélectionner la fenêtre historique du corpus ou All time dans l’espace de test. Vérifier spath, 100 événements uniques et champs event_id, lab_bucket, user, source_ip, event_type, signal. Ne jamais importer sur une instance non autorisée.

**Redha Ferdi | pinkred**
