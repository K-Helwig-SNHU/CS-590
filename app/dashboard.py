import os

import pandas as pd
import plotly.express as px
import psycopg2
import streamlit as st


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "dbname": os.getenv("DB_NAME", "earthquakes"),
    "user": os.getenv("DB_USER", "earthquake_app"),
    "password": os.getenv("DB_PASSWORD", "password"),
}


@st.cache_data
def load_data():
    query = """
        SELECT
            e.earthquake_id,
            e.title,
            e.place,
            e.magnitude,
            e.magnitude_type,
            e.event_time,
            e.updated_time,
            e.longitude,
            e.latitude,
            e.depth_km,
            e.significance,
            e.tsunami,
            e.status,
            e.alert,
            e.event_type,
            e.felt,
            e.cdi,
            e.mmi,
            e.station_count,
            e.minimum_distance,
            e.rms,
            e.azimuthal_gap,
            e.event_url,
            n.network_code
        FROM earthquakes e
        JOIN networks n
            ON e.network_id = n.network_id;
    """

    with psycopg2.connect(**DB_CONFIG) as conn:
        return pd.read_sql_query(query, conn)


def main():
    st.set_page_config(
        page_title="USGS Earthquake Dashboard",
        layout="wide",
    )

    st.title("USGS Earthquake Dashboard")
    st.caption("Magnitude 1.0+ earthquake events loaded from the USGS GeoJSON feed into PostgreSQL.")

    df = load_data()

    st.sidebar.header("Filters")

    min_mag = float(df["magnitude"].min())
    max_mag = float(df["magnitude"].max())

    magnitude_range = st.sidebar.slider(
        "Magnitude range",
        min_value=min_mag,
        max_value=max_mag,
        value=(min_mag, max_mag),
        step=0.1,
    )

    selected_networks = st.sidebar.multiselect(
        "Networks",
        options=sorted(df["network_code"].dropna().unique()),
        default=sorted(df["network_code"].dropna().unique()),
    )

    selected_event_types = st.sidebar.multiselect(
        "Event types",
        options=sorted(df["event_type"].dropna().unique()),
        default=sorted(df["event_type"].dropna().unique()),
    )

    filtered = df[
        (df["magnitude"] >= magnitude_range[0])
        & (df["magnitude"] <= magnitude_range[1])
        & (df["network_code"].isin(selected_networks))
        & (df["event_type"].isin(selected_event_types))
    ]

    total_events = len(filtered)
    max_magnitude = filtered["magnitude"].max()
    network_count = filtered["network_code"].nunique()
    tsunami_count = int(filtered["tsunami"].sum())

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Events", f"{total_events:,}")
    col2.metric("Largest Magnitude", f"{max_magnitude:.2f}")
    col3.metric("Networks", network_count)
    col4.metric("Tsunami Events", tsunami_count)

    st.divider()

    st.subheader("Earthquake Locations")

    map_fig = px.scatter_geo(
        filtered,
        lat="latitude",
        lon="longitude",
        size="magnitude",
        color="magnitude",
        hover_name="title",
        hover_data={
            "place": True,
            "magnitude": True,
            "depth_km": True,
            "network_code": True,
            "event_type": True,
            "latitude": False,
            "longitude": False,
        },
        projection="natural earth",
        title="Earthquake Events by Geographic Location and Magnitude",
    )

    map_fig.update_layout(height=550)

    st.plotly_chart(map_fig, use_container_width=True)

    left_col, right_col = st.columns(2)

    with left_col:
        st.subheader("Earthquakes by Network")

        network_counts = (
            filtered.groupby("network_code")
            .size()
            .reset_index(name="event_count")
            .sort_values("event_count", ascending=False)
        )

        network_fig = px.bar(
            network_counts,
            x="network_code",
            y="event_count",
            title="Event Count by Reporting Network",
            labels={
                "network_code": "Network",
                "event_count": "Event Count",
            },
        )

        st.plotly_chart(network_fig, use_container_width=True)

    with right_col:
        st.subheader("Magnitude Distribution")

        magnitude_fig = px.histogram(
            filtered,
            x="magnitude",
            nbins=30,
            title="Distribution of Earthquake Magnitudes",
            labels={
                "magnitude": "Magnitude",
                "count": "Event Count",
            },
        )

        st.plotly_chart(magnitude_fig, use_container_width=True)

    st.subheader("Event Types")

    event_type_counts = (
        filtered.groupby("event_type")
        .size()
        .reset_index(name="event_count")
        .sort_values("event_count", ascending=False)
    )

    event_type_fig = px.bar(
        event_type_counts,
        x="event_type",
        y="event_count",
        title="Event Count by Event Type",
        labels={
            "event_type": "Event Type",
            "event_count": "Event Count",
        },
    )

    st.plotly_chart(event_type_fig, use_container_width=True)

    st.subheader("Top 10 Largest Events")

    top_events = (
        filtered.sort_values("magnitude", ascending=False)
        .loc[
            :,
            [
                "earthquake_id",
                "magnitude",
                "place",
                "event_time",
                "depth_km",
                "network_code",
                "event_type",
            ],
        ]
        .head(10)
    )

    st.dataframe(top_events, use_container_width=True)


if __name__ == "__main__":
    main()