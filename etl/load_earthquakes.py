import json
import os
from datetime import datetime, timezone
from pathlib import Path

import psycopg2


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "CS-590_Project_Data_Set_1.json"

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "dbname": os.getenv("DB_NAME", "earthquakes"),
    "user": os.getenv("DB_USER", "earthquake_app"),
    "password": os.getenv("DB_PASSWORD", "password"),
}


def convert_timestamp(timestamp_ms):
    if timestamp_ms is None:
        return None

    return datetime.fromtimestamp(timestamp_ms / 1000, tz=timezone.utc)


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def insert_feed(cursor, metadata):
    cursor.execute(
        """
        INSERT INTO data_feeds (
            title,
            source_url,
            api_version,
            generated_at,
            expected_record_count
        )
        VALUES (%s, %s, %s, %s, %s)
        RETURNING feed_id;
        """,
        (
            metadata.get("title"),
            metadata.get("url"),
            metadata.get("api"),
            convert_timestamp(metadata.get("generated")),
            metadata.get("count"),
        ),
    )

    return cursor.fetchone()[0]


def insert_networks(cursor, features):
    network_codes = sorted(
        {
            feature["properties"].get("net")
            for feature in features
            if feature.get("properties", {}).get("net")
        }
    )

    for network_code in network_codes:
        cursor.execute(
            """
            INSERT INTO networks (network_code)
            VALUES (%s)
            ON CONFLICT (network_code) DO NOTHING;
            """,
            (network_code,),
        )

    cursor.execute(
        """
        SELECT network_id, network_code
        FROM networks;
        """
    )

    return {
        network_code: network_id
        for network_id, network_code in cursor.fetchall()
    }


def insert_earthquakes(cursor, feed_id, network_lookup, features):
    inserted_count = 0

    for feature in features:
        properties = feature["properties"]
        geometry = feature["geometry"]
        coordinates = geometry["coordinates"]

        earthquake_id = feature["id"]
        network_code = properties.get("net")
        network_id = network_lookup[network_code]

        longitude = coordinates[0]
        latitude = coordinates[1]
        depth_km = coordinates[2]

        cursor.execute(
            """
            INSERT INTO earthquakes (
                earthquake_id,
                feed_id,
                network_id,
                usgs_code,
                title,
                place,
                magnitude,
                magnitude_type,
                event_time,
                updated_time,
                longitude,
                latitude,
                depth_km,
                significance,
                tsunami,
                status,
                alert,
                event_type,
                felt,
                cdi,
                mmi,
                station_count,
                minimum_distance,
                rms,
                azimuthal_gap,
                event_url,
                detail_url,
                source_ids,
                source_networks,
                product_types
            )
            VALUES (
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s
            )
            ON CONFLICT (earthquake_id) DO NOTHING;
            """,
            (
                earthquake_id,
                feed_id,
                network_id,
                properties.get("code"),
                properties.get("title"),
                properties.get("place"),
                properties.get("mag"),
                properties.get("magType"),
                convert_timestamp(properties.get("time")),
                convert_timestamp(properties.get("updated")),
                longitude,
                latitude,
                depth_km,
                properties.get("sig"),
                bool(properties.get("tsunami")),
                properties.get("status"),
                properties.get("alert"),
                properties.get("type"),
                properties.get("felt"),
                properties.get("cdi"),
                properties.get("mmi"),
                properties.get("nst"),
                properties.get("dmin"),
                properties.get("rms"),
                properties.get("gap"),
                properties.get("url"),
                properties.get("detail"),
                properties.get("ids"),
                properties.get("sources"),
                properties.get("types"),
            ),
        )

        inserted_count += cursor.rowcount

    return inserted_count


def main():
    data = load_json(DATA_FILE)

    metadata = data["metadata"]
    features = data["features"]

    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cursor:
            feed_id = insert_feed(cursor, metadata)
            network_lookup = insert_networks(cursor, features)
            inserted_count = insert_earthquakes(
                cursor,
                feed_id,
                network_lookup,
                features,
            )

        conn.commit()

    print("ETL complete")
    print(f"Source file: {DATA_FILE}")
    print(f"Expected records: {metadata.get('count')}")
    print(f"Networks loaded: {len(network_lookup)}")
    print(f"Earthquakes inserted: {inserted_count}")


if __name__ == "__main__":
    main()