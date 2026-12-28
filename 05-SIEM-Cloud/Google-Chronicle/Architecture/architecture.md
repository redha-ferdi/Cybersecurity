# Architecture de laboratoire

**pinkred Security & SOC Lab — Redha Ferdi**

```mermaid
flowchart LR
 A[Sources fictives] --> B[Transformation UDM]
 B[Transformation UDM] --> C[ImportEvents autorisé]
 C[ImportEvents autorisé] --> D[Règles YARA-L]
 D[Règles YARA-L] --> E[Analyste]
```

Flux chiffrés et authentifiés avec droits limités, supervision des pertes et sauvegarde des configurations. Schéma logique indicatif, non déployé.

---
Brand: pinkred · Redha Ferdi · 2026
