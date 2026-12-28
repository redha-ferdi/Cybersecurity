# pinkred SOC Dashboard

<!-- pinkred:identity:start -->
**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Supervision des alertes et pilotage SOC*
<!-- pinkred:identity:end -->

Ouvrir [dashboard.html](dashboard.html) directement dans un navigateur. Aucun serveur, CDN, tracker ou connexion requis. Filtrer par texte, gravité et source, sélectionner une alerte pour voir les événements, exporter les alertes filtrées en JSON.

Pour régénérer avec votre corpus **fictif** compatible (depuis la racine) :
```bash
python 13-pinkred-SOC-Dashboard/src/build_dashboard.py --input 12-pinkred-SIEM-Simulator/datasets/events.csv
```

Le tableau se base sur le rapport produit par le simulateur, sans métriques SLA inventées. Les preuves sont affichées comme texte ; pas d'action d'administration. L'HTML contient les journaux fournis : ne jamais publier de données réelles ou sensibles. L'import se fait via le script Python et non par un contrôle d'upload dans le navigateur.

---

[Catalogue des playbooks pour traiter les alertes](../09-Incident-Response/Playbooks/README.md)

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
