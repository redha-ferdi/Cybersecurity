# Architecture de laboratoire

**pinkred Security & SOC Lab — Redha Ferdi**

```mermaid
flowchart LR
 A[Sources de test] --> B[Event Collector]
 B[Event Collector] --> C[Event Processor et DSM]
 C[Event Processor et DSM] --> D[Ariel et CRE]
 D[Ariel et CRE] --> E[Console SOC]
```

Flux chiffrés et authentifiés avec droits limités, supervision des pertes et sauvegarde des configurations. Schéma logique indicatif, non déployé.

---
Brand: pinkred · Redha Ferdi · 2026
