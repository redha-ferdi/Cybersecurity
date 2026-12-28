# Matrice des outils et des rôles

**pinkred Security & SOC Lab — Redha Ferdi · v2.1 · 2026**

| Besoin | Outil principal | Rôle autorisé | Preuve |
|---|---|---|---|
| Centraliser et corréler | Splunk Cloud / Enterprise, Chronicle, Wazuh ou QRadar | SOC N1/N2 | ID événement, recherche, fenêtre UTC |
| Examiner un endpoint | EDR / XDR ou antivirus | SOC N2, équipe endpoint | Alerte, processus, statut |
| Examiner sessions et droits | AD, IdP, IAM, MFA/PAM/PIM | IAM/SOC autorisé | Session, rôle, change |
| Examiner les flux | DNS, WAF, proxy, firewall, NetFlow | Réseau/SOC | Flux et journaux minimisés |
| Examiner un message | Passerelle et console messagerie | Messagerie/SOC | Message-ID, en-têtes, verdict |
| Préserver l’information | Stockage d’investigation à accès limité, SHA-256 si pertinent | Analyste habilité | Référence, empreinte, chaîne de conservation |
| Coordonner | ITSM et canal crise approuvé | Responsable incident | Ticket, décisions et chronologie |
| Rétablir | Sauvegarde, supervision et outils d’administration | Exploitation | Validation technique et métier |
| Orchestrer | SOAR, si disponible et approuvé | SOC engineering | Historique, validation et retour arrière |

Les outils exacts et leurs accès dépendent de l'organisation. Ne pas traiter des données réelles dans le simulateur. Un SOAR peut automatiser les actions répétitives ; ce dépôt fournit des procédures humaines, pas de connecteur SOAR opérationnel.

---
Brand: pinkred · Redha Ferdi · 2026
