import csv
import random
from datetime import datetime, timedelta

# Settings
num_rows = 250  
output_file = 'data/subscriptions.csv'

# Example values
countries = ['US', 'UK', 'DE', 'IN', 'CA', 'FR', 'NG', 'AU']
plans = ['free', 'basic', 'pro']
monthly_fees = {'free': 0, 'basic': 19.99, 'pro': 49.99}

# Helper functions
def random_date(start_year=2023, end_year=2023):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    return (start + timedelta(days=random_days)).strftime('%Y-%m-%d')

def last_active(signup):
    signup_dt = datetime.strptime(signup, '%Y-%m-%d')
    delta = datetime.now() - signup_dt
    random_days = random.randint(0, min(delta.days, 365))
    return (signup_dt + timedelta(days=random_days)).strftime('%Y-%m-%d')

# Generate data
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([
        'user_id', 'signup_date', 'country', 'plan', 'monthly_fee',
        'last_active_date', 'is_active', 'sessions_last_30d',
        'support_tickets', 'revenue_to_date'
    ])
    
    for i in range(1001, 1001 + num_rows):
        plan = random.choices(plans, weights=[2, 5, 3])[0]  # more basic users
        signup = random_date()
        last_active_date = last_active(signup)
        is_active = 'yes' if random.random() < 0.7 else 'no'
        sessions = 0 if plan == 'free' else random.randint(1, 100)
        support_tickets = random.randint(0, 5)
        revenue_to_date = 0 if plan == 'free' else round(monthly_fees[plan] * random.randint(1, 12), 2)
        country = random.choice(countries)
        
        writer.writerow([
            i, signup, country, plan, monthly_fees[plan],
            last_active_date, is_active, sessions, support_tickets, revenue_to_date
        ])

print(f"Generated {num_rows} rows in {output_file}")
