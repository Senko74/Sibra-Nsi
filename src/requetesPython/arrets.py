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
    return 2