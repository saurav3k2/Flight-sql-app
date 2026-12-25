import os
import unittest
from unittest.mock import patch

from dbhelper import DB


class FlightQueries(unittest.TestCase):
    def setUp(self):
        with patch.dict(os.environ, {"MYSQL_HOST": ""}):
            self.db = DB()
        self.addCleanup(self.db.close)

    def test_city_union(self):
        self.assertEqual(self.db.fetch_city_name(), ["Delhi", "Patna", "Pune"])

    def test_price_sort(self):
        rows = self.db.fetch_all_flights("Patna", "Delhi")
        self.assertEqual([row[-1] for row in rows], [4250, 4900])

    def test_unknown_route(self):
        self.assertEqual(self.db.fetch_all_flights("Patna", "Pune"), [])

    def test_airline_counts(self):
        self.assertEqual(self.db.fetch_airline_frequency(), (["Skyline", "Horizon"], [3, 2]))

    def test_movements(self):
        self.assertEqual(self.db.busy_airport(), (["Delhi", "Patna", "Pune"], [4, 4, 2]))

    def test_date_order(self):
        dates, counts = self.db.daily_frequency()
        self.assertEqual(dates, ["2026-01-01", "2026-01-02", "2026-01-03"])
        self.assertEqual(counts, [2, 2, 1])
