# Migration V1 → V2

**pinkred Security & SOC Lab — Redha Ferdi**

1. Conserver une copie de la V1 ou créer une branche de sauvegarde.
2. Télécharger et extraire l’archive. Ne pas publier le ZIP lui-même.
3. Déposer les nouveaux dossiers et fichiers dans Cybersecurity ; conserver .git et les éléments propres au dépôt à examiner.
4. Supprimer les anciens dossiers V1 seulement après vérification : 01-governance, 02-audits, 03-risk-management, 04-incident-response, 05-security-lab, 06-automation, 07-awareness. Dans tests/, retirer test_tools.py (migré sous test_legacy_tools.py).
5. Les documents originaux sont répartis dans les nouveaux dossiers, le PDF Botium Toys est conservé. Le README V1 est archivé dans docs/ avec ses anciens liens historiques.
6. Commit : Release V2 - pinkred Security and SOC Lab. Vérifier Actions et README. Aucun changement GitHub automatique.

---
Brand: pinkred · Redha Ferdi · 2026
