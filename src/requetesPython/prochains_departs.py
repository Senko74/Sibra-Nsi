def prochains_departs(connexion, nom_arret, heure_debut):
    curseur = connexion.cursor()
    curseur.execute("""
        SELECT stop_times.arrival_time, routes.route_short_name, trips.trip_headsign
        FROM stop_times
        JOIN stops ON stops.stop_id = stop_times.stop_id
        JOIN trips ON trips.trip_id = stop_times.trip_id
        JOIN routes ON routes.route_id = trips.route_id
        WHERE stops.stop_name = ? AND stop_times.arrival_time >= ?
        ORDER BY stop_times.arrival_time
        LIMIT 10;
    """, (nom_arret, heure_debut))
    resultats = curseur.fetchall()
    if len(resultats) == 0:
        print("Aucun passage trouvé.")
    for tuple in resultats:
        print(tuple)
    
