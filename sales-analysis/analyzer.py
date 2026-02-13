import os
import pandas as pd
from helpers import calculate_total, format_currency

df = pd.read_csv('data/sales.csv')

totals = []
for index, row in df.iterrows():
    total = calculate_total(row['quantity'], row['price'])
    totals.append(total)

df['total'] = totals

print(df)

print(f"Total sales: {format_currency(df['total'].sum())}")

print(f"Average sales: {format_currency(df['total'].mean())}")


print ("current directory:", os.getcwd())

data_path = "data/sales.csv"
if os.path.exists(data_path):
    print(f"Found {data_path}")
else:
    print(f"cannot find {data_path}") 
    print("Make sure you're running from the sales-analysis folder!")


with open('data/sales.csv') as f:
    data = csv.load(f)

df = pd.read_csv('data/file.csv')



# This keeps running even if file doesn't exist
try:
    with open('data.txt', 'r') as f:
        content = f.read()
except FileNotFoundError:
    print("Could not find data.txt")
    content = "default data"
print("Done!")  # Always reaches here