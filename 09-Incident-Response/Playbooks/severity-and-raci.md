# Priorités et RACI (exemples)

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Priorité | Situation indicative | Routage |
|---|---|---|
| P1 — critique | Impact majeur, compromission active d’actifs critiques, fuite crédible grave, propagation | Responsable incident, RSSI, direction/crise et équipes habilitées selon impact |
| P2 — élevée | Suspicion crédible, risque important, impact circonscrit ou non déterminé | SOC N2 et responsable technique, informer RSSI selon procédure |
| P3 — modérée | Signal isolé sans impact constaté ; enquête nécessaire | SOC N1/N2 |
| P4 — faible | Activité explicable ou demande de revue sans indicateur actif | SOC / support selon périmètre |

La sévérité technique d'une règle n'est pas la priorité d'un incident. Réévaluer selon criticité métier, confiance, étendue et évolution. Les délais de SLA doivent être approuvés localement ; aucun SLA fictif n’est imposé ici.

| Activité | N1 | N2 | Resp. incident | Équipe habilitée | Métier / RSSI |
|---|---|---|---|---|---|
| Triage | R | A | I | C | I |
| Investigation | C | R | A | C | I |
| Autoriser confinement | I | C | A | R | C |
| Exécuter correction | I | C | A | R | C |
| Reprise métier | I | C | C | R | A |
| Clôturer et améliorer | C | R | A | C | C |

R = réalise ; A = responsable de la décision/validation ; C = consulté ; I = informé. Selon organisation, les responsabilités RSSI et métier doivent être distinguées. DPO/juridique et communication interviennent selon impact et obligations. Ne jamais retarder une procédure d’urgence approuvée pour compléter un modèle.

---
Brand: pinkred · Redha Ferdi · 2026
