CREATE INDEX idx_earthquakes_event_time
ON earthquakes (event_time);

CREATE INDEX idx_earthquakes_magnitude
ON earthquakes (magnitude);

CREATE INDEX idx_earthquakes_network_id
ON earthquakes (network_id);

CREATE INDEX idx_earthquakes_status
ON earthquakes (status);

CREATE INDEX idx_earthquakes_event_type
ON earthquakes (event_type);

CREATE INDEX idx_earthquakes_lat_lon
ON earthquakes (latitude, longitude);

CREATE INDEX idx_earthquakes_tsunami
ON earthquakes (tsunami);