import pandas as pd

# Path to Excel file
excel_path = "data/force_table.xlsx"

# Read Excel
df = pd.read_excel(excel_path)

print("=== RAW DATA ===")
print(df)

print("\n=== COLUMN NAMES ===")
print(df.columns)

print("\n=== DATA TYPES ===")
print(df.dtypes)
