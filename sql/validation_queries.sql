-- Total earthquakes loaded
SELECT COUNT(*) AS earthquake_count
FROM earthquakes;

-- Total networks
SELECT COUNT(*) AS network_count
FROM networks;

-- Feed metadata
SELECT
    title,
    expected_record_count
FROM data_feeds;

-- Top 10 largest earthquakes
SELECT
    earthquake_id,
    magnitude,
    place
FROM earthquakes
ORDER BY magnitude DESC
LIMIT 10;

-- Earthquakes by network
SELECT
    n.network_code,
    COUNT(*) AS earthquake_count
FROM earthquakes e
JOIN networks n
    ON e.network_id = n.network_id
GROUP BY n.network_code
ORDER BY earthquake_count DESC;

-- Event types
SELECT
    event_type,
    COUNT(*)
FROM earthquakes
GROUP BY event_type
ORDER BY COUNT(*) DESC;

-- Tsunami events
SELECT
    COUNT(*)
FROM earthquakes
WHERE tsunami = TRUE;