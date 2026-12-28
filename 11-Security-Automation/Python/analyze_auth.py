# Author: Redha Ferdi | Brand: pinkred | 2026
"""Compter les échecs d'authentification dans un export CSV local."""
import argparse
import csv
import ipaddress
import json
from collections import Counter
from pathlib import Path

REQUIRED = {"timestamp", "user", "source_ip", "result"}


def analyze(path: Path, threshold: int = 5) -> list[dict]:
    if threshold < 1:
        raise ValueError("Le seuil doit être positif.")
    counts = Counter()
    with Path(path).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError("Colonnes attendues : timestamp,user,source_ip,result")
        for line, row in enumerate(reader, 2):
            user = (row["user"] or "").strip()
            result = (row["result"] or "").strip().lower()
            try:
                ip = str(ipaddress.ip_address((row["source_ip"] or "").strip()))
            except ValueError as exc:
                raise ValueError(f"Adresse IP invalide à la ligne {line}.") from exc
            if not user or not (row["timestamp"] or "").strip() or result not in {"failure", "success"}:
                raise ValueError(f"Événement incomplet ou invalide à la ligne {line}.")
            if result == "failure":
                counts[user, ip] += 1
    return [
        {"user": user, "source_ip": ip, "failures": count}
        for (user, ip), count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
        if count >= threshold
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--threshold", type=int, default=5)
    args = parser.parse_args()
    try:
        alerts = analyze(args.csv_file, args.threshold)
    except (OSError, ValueError, UnicodeError, csv.Error) as exc:
        parser.exit(2, f"Erreur : {exc}\n")
    print(json.dumps(alerts, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
