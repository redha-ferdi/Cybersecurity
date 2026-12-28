# Architecture de laboratoire

**pinkred Security & SOC Lab — Redha Ferdi**

```mermaid
flowchart LR
 A[Sources fictives] --> B[Forwarder ou import autorisé]
 B[Forwarder ou import autorisé] --> C[Index pinkred_lab]
 C[Index pinkred_lab] --> D[Recherche SPL]
 D[Recherche SPL] --> E[Analyste SOC]
```

Flux chiffrés et authentifiés avec droits limités, supervision des pertes et sauvegarde des configurations. Schéma logique indicatif, non déployé.

---
Brand: pinkred · Redha Ferdi · 2026
