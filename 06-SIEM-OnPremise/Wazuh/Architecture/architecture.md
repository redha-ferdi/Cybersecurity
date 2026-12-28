# Architecture de laboratoire

**pinkred Security & SOC Lab — Redha Ferdi**

```mermaid
flowchart LR
 A[Fichiers JSONL fictifs] --> B[Agent Wazuh]
 B[Agent Wazuh] --> C[Manager et règles]
 C[Manager et règles] --> D[Indexer]
 D[Indexer] --> E[Dashboard]
```

Flux chiffrés et authentifiés avec droits limités, supervision des pertes et sauvegarde des configurations. Schéma logique indicatif, non déployé.

---
Brand: pinkred · Redha Ferdi · 2026
