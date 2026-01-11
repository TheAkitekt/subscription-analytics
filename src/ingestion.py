import csv
from datetime import datetime

def read_csv(file_path):
    """Reads CSV and returns list of valid records"""
    records = []
    invalid_rows = []

    with open(file_path, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row_num, row in enumerate(reader, start=2):  # start=2 because of header than norm
            try:
                # Validate types
                row['user_id'] = int(row['user_id'])
                row['signup_date'] = datetime.strptime(row['signup_date'], '%Y-%m-%d')
                row['last_active_date'] = datetime.strptime(row['last_active_date'], '%Y-%m-%d')
                row['country'] = str(row['country']).strip()
                row['plan'] = str(row['plan']).strip().lower()
                row['monthly_fee'] = float(row['monthly_fee'])
                row['is_active'] = str(row['is_active']).strip().lower()
                row['sessions_last_30d'] = int(row['sessions_last_30d'])
                row['support_tickets'] = int(row['support_tickets'])
                row['revenue_to_date'] = float(row['revenue_to_date'])

                # Check logical constraints
                if row['plan'] not in ('free', 'basic', 'pro'):
                    raise ValueError('Invalid plan')
                if row['is_active'] not in ('yes', 'no'):
                    raise ValueError('Invalid is_active')

                records.append(row)

            except Exception as e:
                invalid_rows.append({'row': row_num, 'error': str(e), 'data': row})

    print(f"Loaded {len(records)} valid rows")
    if invalid_rows:
        print(f"{len(invalid_rows)} invalid rows skipped")
        for ir in invalid_rows[:5]:  # show first 5 invalid rows
            print(ir)

    return records
