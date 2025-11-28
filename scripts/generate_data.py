import pandas as pd
import random
import datetime
from faker import Faker

fake = Faker('en_IN')

def generate_transactions(num_records=10000):
    data = []
    categories = ['Food', 'Travel', 'Shopping', 'Utilities', 'Entertainment', 'Transfer']
    merchants = {
        'Food': ['Zomato', 'Swiggy', 'Burger King', 'Chai Point', 'Dominos'],
        'Travel': ['Uber', 'Ola', 'Rapido', 'IRCTC', 'Indigo'],
        'Shopping': ['Amazon', 'Flipkart', 'Myntra', 'Ajio', 'Decathlon'],
        'Utilities': ['BESCOM', 'Jio Postpaid', 'Airtel Broadband', 'Indane Gas'],
        'Entertainment': ['Netflix', 'BookMyShow', 'PVR', 'Spotify'],
        'Transfer': ['Ramesh', 'Suresh', 'Rent', 'Mom', 'Dad']
    }

    start_date = datetime.date(2023, 1, 1)

    for _ in range(num_records):
        cat = random.choice(categories)
        merchant = random.choice(merchants[cat])

        amount = round(random.uniform(50, 5000), 2)
        if cat == 'Transfer':
            amount = round(random.uniform(500, 20000), 2)

        date = start_date + datetime.timedelta(days=random.randint(0, 300))

        data.append({
            "transaction_date": date,
            "amount": amount,
            "description": f"UPI-{merchant}-123456",
            "merchant_name": merchant,
            "category": cat,
            "payment_mode": "UPI"
        })

    df = pd.DataFrame(data)
    # Creating timestamp for Feature Store
    df['event_timestamp'] = pd.to_datetime(df['transaction_date'])
    df['created_timestamp'] = pd.Timestamp.now()

    # Save for Feature Store usage
    os.makedirs('data', exist_ok=True)
    df.to_parquet('data/transaction_stats.parquet')
    print(f"Generated {num_records} transactions to data/transaction_stats.parquet")

if __name__ == "__main__":
    import os
    generate_transactions()
