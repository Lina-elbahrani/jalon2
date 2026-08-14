"""
Script d'automatisation - Observatoire des cybermenaces PME Maroc
Jalon 2 : Collecte automatique quotidienne

Ce script relance automatiquement les scripts de collecte
(URLhaus et AbuseIPDB) chaque jour à une heure fixe.

Il doit rester ouvert (le terminal ne doit pas être fermé) pour continuer
à fonctionner. Alternative : le laisser tourner sur un PC allumé en continu,
ou utiliser une tâche planifiée Windows (voir remarque en bas du fichier).

Documentation module schedule : https://schedule.readthedocs.io
"""

import schedule
import time
import subprocess
import os
from datetime import datetime

# ----------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------

DOSSIER_SCRIPT = os.path.dirname(os.path.abspath(__file__))

# Heure à laquelle lancer la collecte chaque jour (format 24h "HH:MM")
HEURE_COLLECTE = "09:00"

SCRIPTS_A_LANCER = [
    os.path.join(DOSSIER_SCRIPT, "script_de_collecte.py"),
]


def lancer_collecte():
    """
    Exécute chaque script de collecte l'un après l'autre et affiche
    le résultat dans la console.
    """
    print("=" * 60)
    print(f"Collecte automatique déclenchée à {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    for script in SCRIPTS_A_LANCER:
        nom_script = os.path.basename(script)
        print(f"\n--- Lancement de {nom_script} ---")
        try:
            resultat = subprocess.run(
                ["python", script],
                capture_output=True,
                text=True,
                timeout=120,
            )
            print(resultat.stdout)
            if resultat.stderr:
                print("Erreurs éventuelles :", resultat.stderr)
        except Exception as e:
            print(f"Erreur lors du lancement de {nom_script} : {e}")

    print("\nCollecte automatique terminée. En attente du prochain déclenchement.\n")


def main():
    print(f"Automatisation démarrée. Collecte programmée chaque jour à {HEURE_COLLECTE}.")
    print("Laisse cette fenêtre ouverte pour que la collecte continue.")
    print("Appuie sur Ctrl+C pour arrêter.\n")

    schedule.every().day.at(HEURE_COLLECTE).do(lancer_collecte)

    # Optionnel : lancer une première collecte immédiatement au démarrage
    # pour ne pas attendre le lendemain avant de voir un résultat.
    lancer_collecte()

    while True:
        schedule.run_pending()
        time.sleep(30)  # vérifie toutes les 30 secondes s'il est l'heure


if __name__ == "__main__":
    main()

# ----------------------------------------------------------------------
# Remarque : alternative sans laisser le script ouvert en permanence
# ----------------------------------------------------------------------
# Si tu ne veux pas garder ce script lancé en continu, tu peux utiliser
# le Planificateur de tâches de Windows pour exécuter directement
# collecte_urlhaus.py et collecte_abuseipdb.py chaque jour à heure fixe,
# sans passer par le module schedule. Demande-moi si tu veux les étapes
# détaillées pour configurer ça.
