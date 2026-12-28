# Jeu de données commun

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Corrélation et validation de signaux synthétiques / datasets*
<!-- pinkred:identity:end -->

100 événements synthétiques, 8 familles de détection. Les fichiers CSV et JSONL encodent le même corpus sur la période 2026-12-28 08:00–08:26 UTC. Tous les IP sont documentaires (RFC 5737). Des signaux bénins et une frontière de fenêtre testent les faux positifs. Les signaux review sont des marqueurs de scénario, pas des classifications d’une télémétrie réelle.

Schéma : lab, event_id, timestamp UTC, lab_bucket (epoch UTC arrondi à 300 s), source, host, user, source_ip, event_type, signal, message. Chaque événement est unique. Le moteur valide et recalcule la fenêtre ; les adaptateurs de fournisseurs supposent la même normalisation. [Résultat attendu](expected.json).

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
