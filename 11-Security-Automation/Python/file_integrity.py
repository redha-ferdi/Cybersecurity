# Author: Redha Ferdi | Brand: pinkred | 2026
"""Calculer ou vérifier le SHA-256 d'un fichier local."""
import argparse
import hashlib
import hmac
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(path: Path, expected: str) -> bool:
    expected = expected.strip().lower()
    if len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected):
        raise ValueError("Empreinte SHA-256 invalide.")
    return hmac.compare_digest(sha256_file(path), expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--expected", help="Empreinte de référence issue d'une source de confiance")
    args = parser.parse_args()
    try:
        if args.expected is None:
            print(sha256_file(args.file))
        else:
            match = verify(args.file, args.expected)
            print("Empreinte identique" if match else "Empreinte différente")
            return 0 if match else 1
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Erreur : {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
