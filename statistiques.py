"""
Script de statistiques - Observatoire des cybermenaces PME Maroc
Jalon 2 : Statistiques de base sur l'historique collecté

Ce script lit historique_urlhaus.csv et calcule :
- le nombre de menaces ajoutées par jour
- la répartition des menaces par type (threat)

Les résultats sont affichés dans la console ET enregistrés dans deux
fichiers CSV de statistiques, réutilisables plus tard pour le portail
Streamlit (Jalon 3).
"""

import pandas as pd
import os

# ----------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------

DOSSIER_SCRIPT = os.path.dirname(os.path.abspath(__file__))
FICHIER_HISTORIQUE = os.path.join(DOSSIER_SCRIPT, "historique_urlhaus.csv")

FICHIER_STATS_PAR_JOUR = os.path.join(DOSSIER_SCRIPT, "stats_par_jour.csv")
FICHIER_STATS_PAR_TYPE = os.path.join(DOSSIER_SCRIPT, "stats_par_type.csv")


def charger_donnees():
    """
    Charge le CSV d'historique dans un DataFrame pandas.
    """
    if not os.path.isfile(FICHIER_HISTORIQUE):
        print(f"Fichier introuvable : {FICHIER_HISTORIQUE}")
        print("Lance d'abord collecte_urlhaus.py pour créer l'historique.")
        return None

    df = pd.read_csv(FICHIER_HISTORIQUE)
    print(f"{len(df)} lignes chargées depuis {os.path.basename(FICHIER_HISTORIQUE)}")
    return df


def calculer_stats_par_jour(df):
    """
    Calcule le nombre de menaces ajoutées par jour, en se basant sur
    la colonne date_ajout (date réelle de signalement sur URLhaus).
    Les lignes sans date_ajout (anciennes collectes) sont ignorées ici.
    """
    df_valide = df.dropna(subset=["date_ajout"]).copy()

    # On extrait uniquement la date (sans l'heure) depuis date_ajout
    # ex : "2026-07-13 12:29:36 UTC" -> "2026-07-13"
    df_valide["jour"] = df_valide["date_ajout"].str.slice(0, 10)

    stats_jour = (
        df_valide.groupby("jour")
        .size()
        .reset_index(name="nombre_menaces")
        .sort_values("jour")
    )

    return stats_jour


def calculer_stats_par_type(df):
    """
    Calcule la répartition du nombre de menaces par type (colonne threat).
    """
    stats_type = (
        df.groupby("threat")
        .size()
        .reset_index(name="nombre_menaces")
        .sort_values("nombre_menaces", ascending=False)
    )

    return stats_type


def main():
    df = charger_donnees()
    if df is None:
        return

    print("\n--- Statistiques par jour ---")
    stats_jour = calculer_stats_par_jour(df)
    print(stats_jour.to_string(index=False))
    stats_jour.to_csv(FICHIER_STATS_PAR_JOUR, index=False)
    print(f"\nEnregistré dans {os.path.basename(FICHIER_STATS_PAR_JOUR)}")

    print("\n--- Statistiques par type de menace ---")
    stats_type = calculer_stats_par_type(df)
    print(stats_type.to_string(index=False))
    stats_type.to_csv(FICHIER_STATS_PAR_TYPE, index=False)
    print(f"\nEnregistré dans {os.path.basename(FICHIER_STATS_PAR_TYPE)}")


if __name__ == "__main__":
    main()
