import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)
n = 2000

start_date = datetime(2023, 1, 1)

df = pd.DataFrame({
    'customer_id': [f'CUST_{i:04d}' for i in range(1, n+1)],
    'signup_date': [start_date + timedelta(days=random.randint(0, 365)) for _ in range(n)],
    'plan': np.random.choice(['Basic', 'Pro', 'Enterprise'], n, p=[0.5, 0.35, 0.15]),
    'monthly_spend': np.random.normal(85, 30, n).clip(20, 300).round(2),
    'logins_per_month': np.random.poisson(12, n),
    'support_tickets': np.random.poisson(1.5, n),
    'churned': np.random.choice([0, 1], n, p=[0.75, 0.25]),
    'ab_group': np.random.choice(['control', 'treatment'], n)
})

df['signup_date'] = pd.to_datetime(df['signup_date'])
df['tenure_months'] = ((datetime(2024, 1, 1) - df['signup_date']).dt.days // 30)
df['total_spend'] = (df['monthly_spend'] * df['tenure_months']).round(2)

df.to_csv('data/saas_customers.csv', index=False)
print(f"✅ Dataset created: {len(df)} rows")
print(df.head())