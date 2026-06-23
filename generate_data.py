import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(42)
random.seed(42)

# ── CONFIG ──
N_SHIPMENTS = 25000
START_DATE = datetime(2022, 1, 1)
END_DATE   = datetime(2024, 12, 31)

REGIONS     = ['West', 'East', 'South', 'Midwest', 'Northeast']
CARRIERS    = ['FastFreight', 'QuickShip', 'ReliableLog', 'SpeedEx', 'PrimeHaul']
CATEGORIES  = ['Electronics', 'Apparel', 'Furniture', 'Groceries', 'Industrial']
MODES       = ['Ground', 'Air', 'Rail', 'Sea']
STATUSES    = ['Delivered', 'Delayed', 'Lost', 'Returned']

# carrier reliability profiles
CARRIER_OTD = {'FastFreight': 0.91, 'QuickShip': 0.87,
                'ReliableLog': 0.94, 'SpeedEx': 0.83, 'PrimeHaul': 0.89}
CARRIER_COST = {'FastFreight': 1.10, 'QuickShip': 0.95,
                 'ReliableLog': 1.20, 'SpeedEx': 0.88, 'PrimeHaul': 1.05}

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

rows = []
for i in range(N_SHIPMENTS):
    carrier   = random.choice(CARRIERS)
    region    = random.choice(REGIONS)
    category  = random.choice(CATEGORIES)
    mode      = random.choice(MODES)
    ship_date = random_date(START_DATE, END_DATE)
    distance  = round(random.uniform(50, 3000), 1)
    weight    = round(random.uniform(0.5, 500), 1)

    base_days = {'Ground': 5, 'Air': 2, 'Rail': 7, 'Sea': 14}[mode]
    expected_days = base_days + int(distance / 500)
    expected_delivery = ship_date + timedelta(days=expected_days)

    # seasonal delay bump
    month = ship_date.month
    seasonal_bump = 0.08 if month in [11, 12] else 0.03 if month in [6, 7] else 0

    on_time = random.random() < (CARRIER_OTD[carrier] - seasonal_bump)
    delay_days = 0 if on_time else random.randint(1, 14)
    actual_delivery = expected_delivery + timedelta(days=delay_days)

    base_cost = distance * 0.05 * CARRIER_COST[carrier]
    weight_cost = weight * 0.02
    mode_mult = {'Ground': 1.0, 'Air': 2.5, 'Rail': 0.8, 'Sea': 0.6}[mode]
    shipping_cost = round((base_cost + weight_cost) * mode_mult, 2)

    status_roll = random.random()
    if status_roll < 0.92:
        status = 'Delivered'
    elif status_roll < 0.97:
        status = 'Delayed'
    elif status_roll < 0.99:
        status = 'Returned'
    else:
        status = 'Lost'

    delay_reason = None
    if delay_days > 0:
        delay_reason = random.choice([
            'Weather', 'Traffic', 'Customs', 'Carrier Capacity',
            'Incorrect Address', 'Port Congestion', 'Vehicle Breakdown'
        ])

    rows.append({
        'shipment_id':        f'SHP{str(i+1).zfill(6)}',
        'ship_date':          ship_date.strftime('%Y-%m-%d'),
        'expected_delivery':  expected_delivery.strftime('%Y-%m-%d'),
        'actual_delivery':    actual_delivery.strftime('%Y-%m-%d'),
        'carrier':            carrier,
        'region':             region,
        'product_category':   category,
        'delivery_mode':      mode,
        'distance_km':        distance,
        'weight_kg':          weight,
        'shipping_cost_usd':  shipping_cost,
        'on_time':            int(on_time),
        'delay_days':         delay_days,
        'delay_reason':       delay_reason,
        'status':             status,
        'month':              ship_date.month,
        'year':               ship_date.year,
        'quarter':            f"Q{(ship_date.month-1)//3+1}"
    })

df = pd.DataFrame(rows)
os.makedirs('data', exist_ok=True)
df.to_csv('data/shipments.csv', index=False)
print(f"Generated {len(df):,} shipment records")
print(df.dtypes)
print(df.head(3))
