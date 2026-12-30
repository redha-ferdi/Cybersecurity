# pinkred SIEM Simulator

**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Corrélation et validation de signaux synthétiques*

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

**Redha Ferdi | pinkred**
