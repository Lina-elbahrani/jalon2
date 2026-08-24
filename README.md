# Observatoire data-driven des cybermenaces visant les PME au Maroc

Projet de Fin d'Année (PFA) — Été 2026
CMRPI – Espace Maroc Cyberconfiance (EMC)

**Stagiaire :** lina el bahrani
**Encadrante :** Dr. Yasmina Al Marouni


---

## 1. Objectif du projet

Ce projet met en place un prototype léger d'observatoire des cybermenaces
visant les PME marocaines. Il collecte régulièrement des indicateurs de
menaces depuis une source publique de Threat Intelligence (URLhaus), calcule
des statistiques simples, et les rend accessibles via un portail web.

## 2. Structure du projet

```
PFA/
├── collecte_urlhaus.py       # Script de collecte des données (Jalon 1)
├── automatiser_collecte.py   # Automatisation de la collecte quotidienne (Jalon 2)
├── statistiques.py           # Calcul des statistiques (Jalon 2)
├── portail.py                # Portail Streamlit (Jalon 3)
├── historique_urlhaus.csv    # Historique des données collectées
├── stats_par_jour.csv        # Statistiques : nombre de menaces par jour
├── stats_par_type.csv        # Statistiques : répartition par type de menace
├── rapport_pilote.md         # Rapport pilote résumant les tendances observées
└── README.md                 # Ce fichier
```

## 3. Source de données

**URLhaus** (abuse.ch) : base de données publique et gratuite d'URLs
utilisées pour la distribution de malwares. Nécessite une clé d'API
gratuite (Auth-Key), obtenue via https://auth.abuse.ch/.

- Documentation API : https://urlhaus-api.abuse.ch/
- Endpoint utilisé : `/v1/urls/recent/` (URLs signalées récemment)

## 4. Fonctionnement du pipeline

1. **Collecte** (`collecte_urlhaus.py`) : interroge l'API URLhaus,
   récupère les URLs malveillantes récentes, et les enregistre dans
   `historique_urlhaus.csv`. Un système anti-doublons (basé sur l'`id`
   unique de chaque menace) garantit un historique propre.

2. **Automatisation** (`automatiser_collecte.py`) : relance la collecte
   automatiquement chaque jour à heure fixe, grâce au module `schedule`,
   pour construire un historique cumulé sans intervention manuelle.

3. **Statistiques** (`statistiques.py`) : lit l'historique et calcule :
   - le nombre de menaces détectées par jour
   - la répartition des menaces par type
   Les résultats sont exportés dans `stats_par_jour.csv` et
   `stats_par_type.csv`.

4. **Portail** (`portail.py`) : affiche les statistiques sous forme de
   graphiques interactifs via Streamlit (indicateurs clés, évolution
   temporelle, répartition par type, aperçu des dernières menaces).

## 5. Installation et utilisation

### Prérequis
```bash
pip install requests pandas streamlit schedule
```

### Étape 1 : configurer la clé API
Dans `collecte_urlhaus.py`, renseigner la variable `AUTH_KEY` avec une
clé obtenue sur https://auth.abuse.ch/.

### Étape 2 : collecter des données
```bash
python collecte_urlhaus.py
```

### Étape 3 : automatiser la collecte (optionnel, recommandé)
```bash
python automatiser_collecte.py
```

### Étape 4 : calculer les statistiques
```bash
python statistiques.py
```

### Étape 5 : lancer le portail
```bash
streamlit run portail.py
```

## 6. Limites connues du prototype

- Une seule source de données (URLhaus) est utilisée pour cette version.
- Le type de menace observé est presque exclusivement
  `malware_download`, ce qui reflète une limite de l'endpoint utilisé
  plutôt qu'une absence réelle de diversité des menaces.
- L'automatisation nécessite qu'un terminal reste ouvert (alternative
  possible : Planificateur de tâches Windows / cron).

## 7. Pistes d'évolution

- Ajouter une deuxième source (ex. AbuseIPDB) pour croiser les IOCs
  de type IP en plus des URLs.
- Automatiser la collecte via une tâche planifiée serveur (cron), sans
  dépendre d'un terminal ouvert.
- Filtrer ou catégoriser les menaces par secteur d'activité pour se
  rapprocher d'une analyse orientée PME marocaines.
