# Automatisation défensive

Scripts Python autonomes, locaux et sans dépendance externe.

| Script | Usage |
| --- | --- |
| [analyze_auth.py](Python/analyze_auth.py) | Regrouper les échecs de connexion par utilisateur et IP ; isoler les groupes atteignant un seuil |
| [file_integrity.py](Python/file_integrity.py) | Calculer et vérifier une empreinte SHA-256 de fichier |

```bash
python 11-Security-Automation/Python/analyze_auth.py 12-pinkred-SIEM-Simulator/datasets/legacy-auth.csv --threshold 5
python 11-Security-Automation/Python/file_integrity.py 12-pinkred-SIEM-Simulator/datasets/legacy-auth.csv
python -m unittest discover -s tests -v
```

Pour vérifier une empreinte, ajouter `--expected` suivi des 64 caractères hexadécimaux de la valeur de référence. Une correspondance ne garantit pas la provenance du fichier sans référence obtenue d'une source de confiance. Code de sortie 1 si non-correspondance, 2 en cas d'erreur d'entrée.

Les scripts ne contactent aucun système distant et ne modifient pas les fichiers analysés.

---
Brand: pinkred · Redha Ferdi · 2026
