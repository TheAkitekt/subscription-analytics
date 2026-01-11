from src.ingestion import read_csv
from src.ingestion import read_csv
from src.sql_store import create_table, insert_records, fetch_sample

def main():
    # Phase 2: ingest
    records = read_csv('data/subscriptions.csv')
    
    # Phase 3: SQL storage
    create_table()
    insert_records(records)
    print("\nSample from DB:")
    fetch_sample(5)

if __name__ == "__main__":
    main()

def main():
    file_path = 'data/subscriptions.csv'
    records = read_csv(file_path)
    print(f"Sample record:\n{records[0]}")
    
    
    
from src.analytics import (
    total_users,
    active_users,
    arpu,
    revenue_by_plan,
    top_countries_by_revenue
)

def main():
    print("=== Analytics Dashboard ===")

    print(f"Total users: {total_users()}")
    print(f"Active users: {active_users()}")
    print(f"ARPU: €{arpu()}")

    print("\nRevenue by plan:")
    for plan, revenue in revenue_by_plan():
        print(f"  {plan}: €{round(revenue, 2)}")

    print("\nTop countries by revenue:")
    for country, revenue in top_countries_by_revenue():
        print(f"  {country}: €{round(revenue, 2)}")    

if __name__ == "__main__":
    main()
