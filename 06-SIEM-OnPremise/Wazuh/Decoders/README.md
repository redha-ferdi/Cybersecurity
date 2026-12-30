# Décodeur JSON

**pinkred Security & SOC Lab — Redha Ferdi**

*RSSI · Gouvernance cyber, architecture de sécurité & SIEM — Architecture SIEM on-premise et collecte / Wazuh / Decoders*

Utiliser le décodeur JSON natif ; aucun décodeur personnalisé nécessaire pour ce format plat. Le fichier [wazuh-events.jsonl](wazuh-events.jsonl) ajoute lab_correlation_key = compte + IP. Copier uniquement les données synthétiques vers le fichier autorisé. Vérifier les champs via wazuh-logtest.

**Redha Ferdi | pinkred**
