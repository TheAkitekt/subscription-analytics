import sqlite3

DB_FILE = 'db/subscriptions.db'

def create_table():
    """Create subscriptions table if it doesn't exist"""
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions(
            user_id INTEGER PRIMARY KEY,
            signup_date TEXT,
            country TEXT,
            plan TEXT,
            monthly_fee REAL,
            last_active_date TEXT,
            is_active TEXT,
            sessions_last_30d INTEGER,
            support_tickets INTEGER,
            revenue_to_date REAL
        )
        """)
    print("Table created / verified.")

def insert_records(records):
    """Insert a list of records safely"""
    with sqlite3.connect(DB_FILE) as conn:
        for row in records:
            try:
                conn.execute("""
                    INSERT OR IGNORE INTO subscriptions (
                        user_id, signup_date, country, plan, monthly_fee,
                        last_active_date, is_active, sessions_last_30d,
                        support_tickets, revenue_to_date
                    ) VALUES (?,?,?,?,?,?,?,?,?,?)
                """, (
                    row['user_id'], row['signup_date'].strftime('%Y-%m-%d'), row['country'],
                    row['plan'], row['monthly_fee'], row['last_active_date'].strftime('%Y-%m-%d'),
                    row['is_active'], row['sessions_last_30d'], row['support_tickets'], row['revenue_to_date']
                ))
            except sqlite3.Error as e:
                print(f"Error inserting {row['user_id']}: {e}")

    print(f"{len(records)} records inserted (duplicates ignored).")

def fetch_sample(limit=5):
    """Fetch a sample from the database"""
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.execute("SELECT * FROM subscriptions LIMIT ?", (limit,))
        for row in cursor:
            print(row)
