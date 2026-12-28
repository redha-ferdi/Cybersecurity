# Registre des risques — SI fictif

Cotations d'exemple, sans mesure réelle : vraisemblance (V) et impact (I), chacun de 1 à 4 ; S = V × I. Seuils choisis pour l'exercice : 1–4 faible, 5–8 modéré, 9–12 élevé, 13–16 critique. Les priorités finales doivent être validées par les responsables métier.

| ID | Scénario | V | I | S | Traitement envisagé | Responsable proposé |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| R01 | Compromission d'un compte à privilèges | 3 | 4 | 12 | MFA, revue des accès, traces | IAM |
| R02 | Indisponibilité du stockage après incident | 3 | 4 | 12 | Sauvegardes isolées et restauration testée | Exploitation |
| R03 | Divulgation par partage non maîtrisé | 3 | 3 | 9 | Classification et restriction des droits | Données |
| R04 | Retard de correction d'une vulnérabilité exposée | 3 | 4 | 12 | Inventaire, priorisation et fenêtre de maintenance | Infrastructure |
| R05 | Perte de traces nécessaires à une investigation | 2 | 3 | 6 | Centralisation, accès contrôlé, rétention adaptée | SOC |

## Suivi

Renseigner dates, preuves de réalisation et risque résiduel après validation. Faire arbitrer l'acceptation du risque par le propriétaire habilité. Une cotation résiduelle n'est pas attribuée tant que l'efficacité du traitement n'est pas établie.

---
Brand: pinkred · Redha Ferdi · 2026
