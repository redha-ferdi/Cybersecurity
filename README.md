# Cybersecurity | Redha Ferdi

Dépôt technique consacré à la gouvernance de la sécurité, à l'analyse des risques, à la réponse aux incidents et à l'automatisation défensive.

Mon parcours couvre l'infrastructure IT, les opérations, le management technique et les responsabilités RSSI, notamment dans le secteur de la santé. Ce dépôt rassemble des exemples de livrables et des exercices reproductibles pour illustrer ces domaines.

## Explorer le dépôt

| Domaine | Livrable |
| --- | --- |
| Gouvernance | [PSSI : trame et objectifs](01-governance/pssi.md), [NIST CSF 2.0](01-governance/nist-csf.md), [référentiels](01-governance/referentiels.md) |
| Audit | [Étude de cas Botium Toys](02-audits/botium-toys/README.md), [grille d'audit](02-audits/grille-audit.md) |
| Risques | [Registre et plan de traitement](03-risk-management/registre-risques.md), [atelier inspiré d'EBIOS RM](03-risk-management/atelier-ebios.md) |
| Réponse aux incidents | [Phishing](04-incident-response/phishing.md), [ransomware](04-incident-response/ransomware.md), [fiche incident](04-incident-response/fiche-incident.md) |
| Laboratoire SOC | [Analyse de journaux et triage](05-security-lab/README.md), [données fictives](05-security-lab/data/auth.csv), [revue de durcissement](05-security-lab/hardening.md) |
| Automatisation | [Outils Python défensifs](06-automation/README.md), [tests](tests/) |
| Sensibilisation | [Mémo phishing](07-awareness/phishing.md) |

## Exécuter les démonstrations

Python 3.10+ ; aucune dépendance externe.

```bash
python 06-automation/analyze_auth.py 05-security-lab/data/auth.csv
python -m unittest discover -s tests -v
```

## Périmètre et transparence

Les documents sont des modèles et simulations pédagogiques, non des rapports de mission réels. Botium Toys est une organisation fictive du cursus Google Cybersecurity sur Coursera. Les contenus et scripts ont été préparés avec l'assistance d'une IA et doivent être relus et appropriés avant une présentation professionnelle. Aucun accès à un système tiers, aucune donnée client réelle, aucun secret ni identifiant personnel. Les préconisations ne constituent pas une certification ni une attestation de conformité.

Portfolio : https://redha-ferdi.github.io/ (lien utilisable une fois le site publié).

## Interface de démonstration

[Ouvrir le tableau de bord](dashboard/index.html) en local après téléchargement du dépôt (double-clic sur le fichier HTML). Aucun serveur, compte, dépendance externe ni accès réseau requis. Les indicateurs utilisent les exemples existants ; les résultats ne représentent pas un système réel.

