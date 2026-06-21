CREATE TABLE data_feeds (
    feed_id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    source_url TEXT,
    api_version TEXT,
    generated_at TIMESTAMPTZ,
    expected_record_count INTEGER,
    imported_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE networks (
    network_id SERIAL PRIMARY KEY,
    network_code TEXT NOT NULL UNIQUE
);

CREATE TABLE earthquakes (
    earthquake_id TEXT PRIMARY KEY,

    feed_id INTEGER NOT NULL REFERENCES data_feeds(feed_id),
    network_id INTEGER NOT NULL REFERENCES networks(network_id),

    usgs_code TEXT NOT NULL,
    title TEXT NOT NULL,
    place TEXT NOT NULL,

    magnitude NUMERIC(4,2),
    magnitude_type TEXT,

    event_time TIMESTAMPTZ NOT NULL,
    updated_time TIMESTAMPTZ,

    longitude NUMERIC(9,6) NOT NULL,
    latitude NUMERIC(8,6) NOT NULL,
    depth_km NUMERIC(8,3),

    significance INTEGER,
    tsunami BOOLEAN NOT NULL DEFAULT FALSE,

    status TEXT,
    alert TEXT,
    event_type TEXT,

    felt INTEGER,
    cdi NUMERIC(4,2),
    mmi NUMERIC(4,2),

    station_count INTEGER,
    minimum_distance NUMERIC(10,5),
    rms NUMERIC(6,3),
    azimuthal_gap NUMERIC(6,2),

    event_url TEXT,
    detail_url TEXT,

    source_ids TEXT,
    source_networks TEXT,
    product_types TEXT,

    CONSTRAINT chk_latitude
        CHECK (latitude BETWEEN -90 AND 90),

    CONSTRAINT chk_longitude
        CHECK (longitude BETWEEN -180 AND 180),

    CONSTRAINT chk_magnitude
        CHECK (magnitude IS NULL OR magnitude >= 0),

    CONSTRAINT chk_depth
        CHECK (depth_km IS NULL OR depth_km >= -20),

    CONSTRAINT chk_significance
        CHECK (significance IS NULL OR significance >= 0),

    CONSTRAINT chk_felt
        CHECK (felt IS NULL OR felt >= 0)
);