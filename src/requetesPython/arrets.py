def rechercher_arrets(connexion, mot_cle):
    """Affiche tous les arrêts dont le nom contient le mot_cle."""
    curseur = connexion.cursor()
    requete = """
        SELECT stop_id, stop_name
        FROM stops
        WHERE stop_name LIKE ?
        ORDER BY stop_name;
    """
    curseur.execute(requete, (f"%{mot_cle}%",))
    resultats = curseur.fetchall()

    if not resultats:
        print("Aucun arrêt trouvé.")
    else:
        for tuple in resultats:
            print(tuple)
    

def lignes_par_arret(connexion, nom_arret):
    curseur = connexion.cursor()
    curseur.execute("""
        SELECT DISTINCT routes.route_short_name, routes.route_long_name
        FROM routes
        JOIN trips ON trips.route_id = routes.route_id
        JOIN stop_times ON stop_times.trip_id = trips.trip_id
        JOIN stops ON stops.stop_id = stop_times.stop_id
        WHERE stops.stop_name = ?
        ORDER BY routes.route_short_name;
    """, (nom_arret,))
    resultats = curseur.fetchall()
    if len(resultats) == 0:
        print("Aucune ligne trouvée pour cet arrêt.")
    for tuple in resultats:
        print(tuple)
