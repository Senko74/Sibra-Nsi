import sqlite3


def connecter_bdd(nom_fichier="sibra.db"):
  """Établit la connexion avec la base SQLite et active les clés étrangères."""
  connexion = sqlite3.connect(nom_fichier)
  connexion.execute("PRAGMA foreign_keys = ON;")
  return connexion


def rechercher_arrets(connexion, mot_cle):
  """Affiche tous les arrêts dont le nom contient le mot_cle."""
  curseur = connexion.cursor()
  # L'opérateur LIKE avec % permet de chercher une sous-chaîne
  requete = """
        SELECT stop_id, stop_name
        FROM stops
        WHERE stop_name LIKE ?
        ORDER BY stop_name;
    """
  # Le paramètre doit être passé dans un tuple (d'où la virgule)
  curseur.execute(requete, (f"%{mot_cle}%",))
  resultats = curseur.fetchall()

  if not resultats:
    print("Aucun arrêt trouvé.")
  else:
    for stop_id, stop_name in resultats:
      print(f"- {stop_name} (ID : {stop_id})")


def lignes_par_arret(connexion, nom_arret):
  """Affiche les lignes (numéro et nom) passant par l'arrêt exact nom_arret."""
  curseur = connexion.cursor()
  # À COMPLÉTER
  requete = """
        SELECT ...
    """
  curseur.execute(requete, (nom_arret,))
  resultats = curseur.fetchall()

  # À COMPLÉTER : afficher proprement les résultats


def prochains_departs(connexion, nom_arret, heure_debut):
  """Affiche les 10 prochains passages à nom_arret à partir de heure_debut (format 'HH:MM:SS')."""
  curseur = connexion.cursor()
  # À COMPLÉTER : requête SQL avec LIMIT 10 + affichage
  pass

def trajet_direct(connexion, arret_depart, arret_arrivee, heure):
    """ affiche les bus permettant d'aller directement de l'arrêt A à l'arrêt B après \texttt{heure}, en affichant l'heure de départ, l'heure d'arrivée et la durée du trajet en minutes.
    """
    pass



# --- Programme principal ---
if __name__ == "__main__":
  conn = connecter_bdd("sibra.db")

  # Exemple de test de la première fonction :
  print("--- Test recherche d'arrêt ---")
  rechercher_arrets(conn, "Bonlieu")

  # À COMPLÉTER : créer un menu interactif avec une boucle while
  # proposant les différentes recherches à l'utilisateur.

  conn.close()