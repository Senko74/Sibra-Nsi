SELECT stop_times.arrival_time, routes.route_short_name, trips.trip_headsign
FROM stop_times
JOIN stops ON stops.stop_id = stop_times.stop_id
JOIN trips ON trips.trip_id = stop_times.trip_id
JOIN routes ON routes.route_id = trips.route_id
WHERE stops.stop_name = 'Bonlieu'
  AND stop_times.arrival_time >= '07:30:00'
  AND stop_times.arrival_time <= '08:30:00'
ORDER BY stop_times.arrival_time;