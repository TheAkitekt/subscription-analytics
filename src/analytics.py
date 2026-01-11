import sqlite3

DB_FILE = 'db/subscriptions.db'

def total_users():
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT COUNT(*) FROM subscriptions"
        ).fetchone()[0]

def active_users():
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT COUNT(*) FROM subscriptions WHERE is_active = 'yes'"
        ).fetchone()[0]

def arpu():
    with sqlite3.connect(DB_FILE) as conn:
        total_revenue = conn.execute(
            "SELECT SUM(revenue_to_date) FROM subscriptions"
        ).fetchone()[0]

        total_users = conn.execute(
            "SELECT COUNT(*) FROM subscriptions"
        ).fetchone()[0]

    return round(total_revenue / total_users, 2) if total_users else 0

def revenue_by_plan():
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            """
            SELECT plan, SUM(revenue_to_date)
            FROM subscriptions
            GROUP BY plan
            ORDER BY SUM(revenue_to_date) DESC
            """
        ).fetchall()

def top_countries_by_revenue(limit=5):
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            """
            SELECT country, SUM(revenue_to_date) AS revenue
            FROM subscriptions
            GROUP BY country
            ORDER BY revenue DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()
