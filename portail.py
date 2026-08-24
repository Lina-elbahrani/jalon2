"""
Portail Streamlit - Observatoire des cybermenaces PME Maroc
Jalon 3 : Portail de visualisation des statistiques

Ce portail affiche les statistiques calculées par statistiques.py :
- évolution du nombre de menaces dans le temps
- répartition par type de menace
- un aperçu des dernières menaces collectées

Pour le lancer :
    streamlit run portail.py
"""

import streamlit as st
import pandas as pd
import os

# ----------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------

DOSSIER_SCRIPT = os.path.dirname(os.path.abspath(__file__))
FICHIER_HISTORIQUE = os.path.join(DOSSIER_SCRIPT, "historique_urlhaus.csv")
FICHIER_STATS_PAR_JOUR = os.path.join(DOSSIER_SCRIPT, "stats_par_jour.csv")
FICHIER_STATS_PAR_TYPE = os.path.join(DOSSIER_SCRIPT, "stats_par_type.csv")

st.set_page_config(
    page_title="Observatoire Cybermenaces PME Maroc",
    page_icon="🛡️",
    layout="wide",
)

# ----------------------------------------------------------------------
# Chargement des données
# ----------------------------------------------------------------------


@st.cache_data(ttl=300)  # recharge les données toutes les 5 minutes
def charger_csv(chemin):
    if not os.path.isfile(chemin):
        return None
    return pd.read_csv(chemin)


df_historique = charger_csv(FICHIER_HISTORIQUE)
df_stats_jour = charger_csv(FICHIER_STATS_PAR_JOUR)
df_stats_type = charger_csv(FICHIER_STATS_PAR_TYPE)

# ----------------------------------------------------------------------
# En-tête
# ----------------------------------------------------------------------

st.title("🛡️ Observatoire data-driven des cybermenaces visant les PME au Maroc")
st.caption("Source de données : URLhaus (abuse.ch) — Projet CMRPI / Espace Maroc Cyberconfiance")

if df_historique is None:
    st.error(
        "Aucune donnée trouvée. Lance d'abord collecte_urlhaus.py puis "
        "statistiques.py pour générer les fichiers nécessaires."
    )
    st.stop()

# ----------------------------------------------------------------------
# Indicateurs clés (KPIs)
# ----------------------------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total de menaces collectées", len(df_historique))

with col2:
    nb_actives = (df_historique["url_status"] == "online").sum()
    st.metric("Menaces actuellement actives", nb_actives)

with col3:
    nb_types = df_historique["threat"].nunique()
    st.metric("Types de menaces distincts", nb_types)

st.divider()

# ----------------------------------------------------------------------
# Évolution dans le temps
# ----------------------------------------------------------------------

st.subheader("📈 Évolution du nombre de menaces par jour")

if df_stats_jour is not None and not df_stats_jour.empty:
    df_stats_jour_affichage = df_stats_jour.set_index("jour")
    st.bar_chart(df_stats_jour_affichage["nombre_menaces"])
    st.dataframe(df_stats_jour, use_container_width=True, hide_index=True)
else:
    st.info(
        "Pas encore assez de données pour afficher une évolution par jour. "
        "Lance statistiques.py après quelques jours de collecte."
    )

st.divider()

# ----------------------------------------------------------------------
# Répartition par type de menace
# ----------------------------------------------------------------------

st.subheader("🧩 Répartition par type de menace")

if df_stats_type is not None and not df_stats_type.empty:
    col_gauche, col_droite = st.columns([2, 1])

    with col_gauche:
        df_stats_type_affichage = df_stats_type.set_index("threat")
        st.bar_chart(df_stats_type_affichage["nombre_menaces"])

    with col_droite:
        st.dataframe(df_stats_type, use_container_width=True, hide_index=True)
else:
    st.info("Pas encore de statistiques par type. Lance statistiques.py.")

st.divider()

# ----------------------------------------------------------------------
# Aperçu des dernières menaces collectées
# ----------------------------------------------------------------------

st.subheader("🕵️ Dernières menaces collectées")

nb_lignes_a_afficher = st.slider(
    "Nombre de lignes à afficher", min_value=5, max_value=100, value=20
)

colonnes_affichage = ["date_ajout", "threat", "host", "url_status", "tags"]
colonnes_disponibles = [c for c in colonnes_affichage if c in df_historique.columns]

df_recent = (
    df_historique.dropna(subset=["date_ajout"])
    .sort_values("date_ajout", ascending=False)
    .head(nb_lignes_a_afficher)
)

st.dataframe(df_recent[colonnes_disponibles], use_container_width=True, hide_index=True)

# ----------------------------------------------------------------------
# Pied de page
# ----------------------------------------------------------------------

st.divider()
st.caption(
    "Projet de Fin d'Année (PFA) — CMRPI / Espace Maroc Cyberconfiance — 2026"
)