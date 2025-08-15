import pandas as pd
import os
from datetime import datetime

# === Load Data ===
input_path = "data/data.csv"
output_path = f"cleaned/cleaned_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

df = pd.read_csv(input_path, encoding='latin1')

df = df.dropna(subset=['InvoiceNo', 'CustomerID'  , 'Quantity', 'UnitPrice'])
df = df[df['Quantity'] > 0]
df = df[df['UnitPrice'] > 0]
df['Countru'] = df['Country'].str.strip().str.title()

os.makedirs("cleaned", exist_ok=True)
df.to_csv(output_path, index=False)