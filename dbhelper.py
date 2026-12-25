"""Read-only queries for a local demo or a configured MySQL database."""

import os
import sqlite3
from contextlib import closing

DEMO_ROWS = [
    ("Skyline", "Patna", "Delhi", "PAT → DEL", "08:10", "1h 45m", 4900, "2026-01-02"),
    ("Horizon", "Patna", "Delhi", "PAT → DEL", "13:30", "1h 55m", 4250, "2026-01-01"),
    ("Horizon", "Delhi", "Pune", "DEL → PNQ", "16:00", "2h 05m", 5600, "2026-01-02"),
    ("Skyline", "Pune", "Patna", "PNQ → PAT", "09:30", "2h 10m", 6100, "2026-01-03"),
    ("Skyline", "Delhi", "Patna", "DEL → PAT", "12:10", "1h 45m", 4350, "2026-01-01"),
]


class DB:
    def __init__(self):
        self.demo = not os.getenv("MYSQL_HOST")
        if self.demo:
            self.conn = sqlite3.connect(":memory:")
            self.conn.execute("""
                CREATE TABLE flights (
                    Airline TEXT, Source TEXT, Destination TEXT, Route TEXT,
                    Dep_Time TEXT, Duration TEXT, Price INTEGER, Date_of_Journey TEXT
                )
            """)
            self.conn.executemany("INSERT INTO flights VALUES (?,?,?,?,?,?,?,?)", DEMO_ROWS)
        else:
            import mysql.connector
            self.conn = mysql.connector.connect(
                host=os.environ["MYSQL_HOST"], user=os.environ["MYSQL_USER"],
                password=os.environ["MYSQL_PASSWORD"],
                database=os.getenv("MYSQL_DATABASE", "flights"),
                connection_timeout=8,
            )

    def close(self):
        self.conn.close()

    def _query(self, sql, params=()):
        with closing(self.conn.cursor()) as cursor:
            cursor.execute(sql, params)
            return cursor.fetchall()

    def fetch_city_name(self):
        rows = self._query("""
            SELECT Source AS city FROM flights WHERE Source IS NOT NULL
            UNION SELECT Destination FROM flights WHERE Destination IS NOT NULL
            ORDER BY city
        """)
        return [row[0] for row in rows]

    def fetch_all_flights(self, source, destination):
        marker = "?" if self.demo else "%s"
        return self._query(f"""
            SELECT Airline, Route, Dep_Time, Duration, Price FROM flights
            WHERE Source = {marker} AND Destination = {marker}
            ORDER BY Price, Dep_Time
        """, (source, destination))

    def _series(self, sql):
        rows = self._query(sql)
        return [row[0] for row in rows], [row[1] for row in rows]

    def fetch_airline_frequency(self):
        return self._series("""
            SELECT Airline, COUNT(*) FROM flights
            GROUP BY Airline ORDER BY COUNT(*) DESC, Airline
        """)

    def busy_airport(self):
        return self._series("""
            SELECT city, COUNT(*) FROM (
                SELECT Source AS city FROM flights
                UNION ALL SELECT Destination AS city FROM flights
            ) AS stops WHERE city IS NOT NULL
            GROUP BY city ORDER BY COUNT(*) DESC, city
        """)

    def daily_frequency(self):
        return self._series("""
            SELECT Date_of_Journey, COUNT(*) FROM flights
            GROUP BY Date_of_Journey ORDER BY Date_of_Journey
        """)
