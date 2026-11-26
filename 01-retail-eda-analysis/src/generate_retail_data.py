"""
#for terminal:
python3 -m venv venv
source venv/bin/activate
pip install pandas
"""


import numpy as np
import pandas as pd
from pathlib import Path

# Находим корень проекта 01-retail-eda-analysis (на уровень выше папки src)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
output_path = PROJECT_ROOT / 'data' / 'retail_orders_raw.csv'

np.random.seed(42)
n = 5000

categories = ['Электроника', 'Одежда и обувь', 'Дом и сад', 'Красота и здоровье', 'Спорт и отдых']
cities = ['Москва', 'Санкт-Петербург', 'Екатеринбург', 'Казань', 'Новосибирск']
payment_methods = ['Карта онлайн', 'СБП', 'При получении']

dates = pd.date_range(start='2025-01-01', end='2025-12-31', periods=n)
df = pd.DataFrame({
    'order_id': [f'ORD-{10000 + i}' for i in range(n)],
    'order_date': dates.strftime('%Y-%m-%d'),
    'customer_id': np.random.randint(1001, 2500, size=n),
    'city': np.random.choice(cities, size=n, p=[0.40, 0.25, 0.13, 0.12, 0.10]),
    'category': np.random.choice(categories, size=n, p=[0.25, 0.30, 0.20, 0.15, 0.10]),
    'quantity': np.random.choice([1, 2, 3, 4, 5], size=n, p=[0.55, 0.25, 0.10, 0.06, 0.04]),
    'unit_price': np.round(np.random.lognormal(mean=7.8, sigma=0.8, size=n), -1),
    'discount_pct': np.random.choice([0, 5, 10, 15, 20, 30], size=n, p=[0.40, 0.20, 0.15, 0.12, 0.08, 0.05]),
    'payment_method': np.random.choice(payment_methods, size=n, p=[0.50, 0.35, 0.15]),
    'is_returned': np.random.choice([0, 1], size=n, p=[0.91, 0.09])
})

# Добавляем "грязь" реального мира:
df.loc[np.random.choice(df.index, 180, replace=False), 'city'] = np.nan
df.loc[np.random.choice(df.index, 95, replace=False), 'payment_method'] = np.nan
df.loc[np.random.choice(df.index, 25, replace=False), 'quantity'] = -1
df.loc[np.random.choice(df.index, 15, replace=False), 'unit_price'] = -500

duplicates = df.sample(45, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

df = df.sample(frac=1, random_state=42).reset_index(drop=True)

df.to_csv(output_path, index=False)
print(f"Датасет retail_orders_raw.csv создан! Всего строк: {len(df)}")
