# pinkred SIEM Simulator

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Corrélation et validation de signaux synthétiques*
<!-- pinkred:identity:end -->

Moteur Python local, sans dépendance, sans connexion réseau ni commande de remédiation. Les huit règles analysent un schéma synthétique commun. Les marqueurs review sont préclassés ; ce n’est pas un SIEM d’entreprise.

Depuis la racine :
```bash
python 12-pinkred-SIEM-Simulator/src/pinkred_siem.py
python 12-pinkred-SIEM-Simulator/src/pinkred_siem.py 12-pinkred-SIEM-Simulator/datasets/events.csv --output report.json
python -m unittest discover -s tests -v
```

Entrées CSV, JSONL ou tableau JSON du même schéma. Fichier de sortie créé sans écrasement. [Corpus](datasets/) · [Catalogue](detection-rules/) · [Rapport exemple](reports/sample-report.json) · [Laboratoire V1](legacy-lab.md).

```mermaid
flowchart LR
 A[CSV JSONL fictifs] --> B[Validation schéma et UTC]
 B --> C[Corrélation 5 min]
 B --> D[Règles de signal]
 C --> E[Rapport JSON et preuves]
 D --> E
 E --> F[Dashboard et revue humaine]
```

---

[Correspondance des huit règles avec les playbooks](../09-Incident-Response/Playbooks/README.md)

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
