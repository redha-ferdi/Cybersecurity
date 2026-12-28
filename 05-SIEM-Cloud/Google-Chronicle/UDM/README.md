# Mapping UDM

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Architecture SIEM cloud et journalisation / Google Chronicle / UDM*
<!-- pinkred:identity:end -->

[udm-events.jsonl](udm-events.jsonl) contient des objets UDM candidats, et non le corps complet ImportEvents. Ne pas les envoyer sans validation du schéma, du tenant et de la période. Le format utilise des champs camelCase JSON pour l’API ; les règles YARA-L utilisent des noms snake_case. L’API moderne attend une enveloppe inlineSource.events[].udm. [Documentation](https://docs.cloud.google.com/chronicle/docs/reference/ingestion-methods).

Mapping : timestamp → metadata.eventTimestamp ; event_type + signal → metadata.productEventType ; event_id → metadata.productLogId ; host → target.hostname ; user → principal.user.userid ; source_ip → principal.ip. Pour les événements non-authentification, GENERIC_EVENT est un type de démonstration ; en production choisir les types UDM adaptés et leurs champs requis.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
