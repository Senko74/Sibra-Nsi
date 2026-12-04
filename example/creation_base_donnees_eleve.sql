PRAGMA foreign_keys = ON;

CREATE TABLE routes (
    route_id TEXT PRIMARY KEY,
    route_short_name TEXT NOT NULL,
    route_long_name TEXT NOT NULL
);

CREATE TABLE stops (
	stop_id TEXT PRIMARY KEY,
	stop_name TEXT,
	stop_lat REAL,
	stop_lon REAL
);

CREATE TABLE trips (
    trip_id TEXT PRIMARY KEY,
    route_id TEXT NOT NULL,
    trip_headsign TEXT,
    FOREIGN KEY (route_id) REFERENCES routes(route_id)
);

CREATE TABLE stop_times (
	trip_id TEXT,
	stop_id TEXT,
	arrival_time TEXT,
	departure_time TEXT,
	stop_sequence INTEGER,
	PRIMARY KEY(trip_id, stop_sequence),
	FOREIGN KEY(trip_id) REFERENCES trips(trip_id)
	FOREIGN KEY(stop_id) REFERENCES stops(stop_id)
);