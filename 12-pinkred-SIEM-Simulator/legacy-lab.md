# Laboratoire SOC — échecs d'authentification

## Objectif
Apprendre à transformer un export de journaux fictif en signal de triage reproductible.

Depuis la racine du dépôt :

```bash
python 11-Security-Automation/Python/analyze_auth.py 12-pinkred-SIEM-Simulator/datasets/legacy-auth.csv --threshold 5
```

**Attendu** : une alerte concernant svc-demo et 198.51.100.24 (5 échecs). Le compte bob a un seul échec ; son événement réussi n'est pas compté.

## Analyse
Une répétition d'échecs peut indiquer une tentative non autorisée, une configuration incorrecte ou une erreur utilisateur. Vérifier le contexte, la légitimité de la source, les autres événements liés au compte et le périmètre de l'activité. Le seuil déclenche une investigation, pas une attribution de malveillance.

## Limites
Comptage sur la totalité du fichier fourni, sans fenêtre temporelle, corrélation SIEM ni action de blocage. Les adresses utilisées appartiennent aux plages documentaires et les comptes sont fictifs. L'objectif est la démonstration locale, pas la détection en production.

---
Brand: pinkred · Redha Ferdi · 2026
