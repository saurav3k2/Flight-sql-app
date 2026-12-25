"""Flight explorer with an offline demo and optional MySQL connection."""

import logging
from contextlib import closing

import pandas as pd
import plotly.express as px
import streamlit as st

from dbhelper import DB


def explore(db):
    if db.demo:
        st.caption("Demo · Five fictional flights · Prices in INR")
    search, charts = st.tabs(["Find flights", "Traffic patterns"])
    with search:
        cities = db.fetch_city_name()
        if len(cities) < 2:
            st.info("At least two cities are needed to compare routes.")
            return
        left, right = st.columns(2)
        source = left.selectbox("From", cities, index=cities.index("Patna") if db.demo else 0)
        destination = right.selectbox("To", [city for city in cities if city != source])
        flights = db.fetch_all_flights(source, destination)
        if flights:
            frame = pd.DataFrame(flights, columns=[
                "Airline", "Route", "Departure", "Duration", "Price"
            ])
            st.dataframe(frame, hide_index=True)
        else:
            st.info("No flights on this route. Try a different destination.")
    with charts:
        airline, counts = db.fetch_airline_frequency()
        city, movements = db.busy_airport()
        dates, totals = db.daily_frequency()
        st.plotly_chart(px.bar(x=airline, y=counts, title="Flights by airline",
                               labels={"x": "Airline", "y": "Flights"}))
        st.plotly_chart(px.bar(x=city, y=movements, title="Arrivals and departures",
                               labels={"x": "City", "y": "Movements"}))
        st.caption("Each flight counts once at departure and once at arrival.")
        st.plotly_chart(px.line(x=dates, y=totals, markers=True, title="Daily flights",
                                labels={"x": "Journey date", "y": "Flights"}))


st.set_page_config(page_title="Flight analytics")
st.title("Flight analytics")
try:
    with closing(DB()) as database:
        explore(database)
except KeyError:
    st.error("Set MYSQL_USER and MYSQL_PASSWORD or unset MYSQL_HOST for the demo.")
except Exception:
    logging.exception("Flight dashboard failed")
    st.error("Could not load flight data. Check the server logs and database configuration.")
