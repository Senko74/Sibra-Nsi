SELECT routes.route_short_name, dep.arrival_time, arr.arrival_time
FROM stop_times dep
JOIN stop_times arr ON arr.trip_id = dep.trip_id
JOIN stops s1 ON s1.stop_id = dep.stop_id
JOIN stops s2 ON s2.stop_id = arr.stop_id
JOIN trips ON trips.trip_id = dep.trip_id
JOIN routes ON routes.route_id = trips.route_id
WHERE s1.stop_name = 'Gare Quai Nord'
  AND s2.stop_name = 'Campus'
  AND dep.stop_sequence < arr.stop_sequence
ORDER BY dep.arrival_time;