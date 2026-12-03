PRAGMA foreign_keys = ON;

CREATE TABLE routes (
    route_id TEXT PRIMARY KEY,
    route_short_name TEXT NOT NULL,
    route_long_name TEXT NOT NULL
);

CREATE TABLE stops (
    /* A COMPLETER */
	/* REAL pour le domaine des réels */
);

CREATE TABLE trips (
    trip_id TEXT PRIMARY KEY,
    route_id TEXT NOT NULL,
    trip_headsign TEXT,
    FOREIGN KEY (route_id) REFERENCES routes(route_id)
);

CREATE TABLE stop_times (
    /* A COMPLETER */
	/* INTEGER pour les entiers */
);
