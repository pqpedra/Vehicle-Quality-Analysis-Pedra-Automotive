import pandas as pd

# Assuming the CSV file is in the same folder as this script
file_path = 'sales_data_sample.csv'

try:
    sales_df = pd.read_csv(file_path)
except UnicodeDecodeError:
    # Try different encoding if default fails
    sales_df = pd.read_csv(file_path, encoding='latin1')

# Display first 5 rows
print(sales_df.head())

# Display dataset info (data types, non-null counts)
print(sales_df.info())

# Display basic stats for numerical columns
print(sales_df.describe())

# Print column names
print(sales_df.columns)