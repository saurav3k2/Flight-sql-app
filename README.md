# Flight analytics with SQL and Streamlit

Compare fares for a city pair, then explore how traffic varies by airline, city and date. The default app runs entirely on five fictional flights in an in-memory SQLite database. It does not query live schedules.

## Run the demo

In a Python 3.12 virtual environment, run these commands from the repository root with `MYSQL_HOST` unset.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Select **Patna → Delhi** to see two fares, ₹4,250 and ₹4,900, sorted by price. Try **Patna → Pune** to see the empty route state.

## What the queries count

| Question | SQL technique | Demo result |
| --- | --- | --- |
| Which cities appear on either side of a route? | UNION removes duplicates | 3 cities |
| Which cities see the most activity? | UNION ALL retains arrivals and departures | Delhi and Patna tie at 4 movements each |
| How many flights depart on each date? | GROUP BY with chronological ordering | 2, 2 and 1 flights |

The five flights produce ten city movements. Counting distinct cities instead would understate traffic. See the [SQL queries](dbhelper.py) and [dashboard](app.py).

## Verify the results

`python -m unittest -v test_flight_queries` runs six checks with the Python standard library.

## Use your own MySQL data

Set `MYSQL_HOST`, `MYSQL_USER` and `MYSQL_PASSWORD` in the server environment. Use a read-only account. The database defaults to `flights` unless overridden by `MYSQL_DATABASE`. Its `flights` table needs Airline, Source, Destination, Route, Dep_Time, Duration, Price and Date_of_Journey. Use numeric prices and a DATE column for chronological sorting. The app only reads this table.
