
import pandas as pd

# EXERCISE 1: Load the retail sales data
df = pd.read_csv('data/retail_sales.csv')

print("First 5 rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

# EXERCISE 2: Filter by region

south = df[df['region'] == 'South']

print("\nNumber of South sales:")
print(len(south))

print("\nFirst 5 South sales:")
print(south.head())

# EXERCISE 3: Top 5 by revenue

top_5 = df.sort_values('revenue', ascending=False).head(5)

print("\nTop 5 sales by revenue:")
print(top_5)

# EXERCISE 4: Two-condition filter

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("\nNumber of big South sales:")
print(len(big_south))

print("\nFirst 5 big South sales:")
print(big_south.head())

# EXERCISE 5: A new column

df['per_unit'] = df['revenue'] / df['quantity']

print("\nFirst 5 rows with per_unit:")
print(df.head())

print("\nAverage per-unit price:")
print(df['per_unit'].mean())

# EXERCISE 6: Unique values

print("\nUnique regions:")
print(df['region'].unique())

print("\nNumber of sales per region:")
print(df['region'].value_counts())

# EXERCISE 7: Select columns

selected = df[['region', 'product', 'revenue']]

print("\nSelected columns:")
print(selected.head())

print("\nShape of selected DataFrame:")
print(selected.shape)

# EXERCISE 8: Save

df.to_csv('data/explored.csv', index=False)

print("\nExplored data successfully saved!")
