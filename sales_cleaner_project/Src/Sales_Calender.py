import pandas as pd
from datetime import datetime

#file path
Raw_file = r"C:\Users\91917\Desktop\sales_cleaner_project\Data\raw_sales_sample.csv"
Product_file = r"C:\Users\91917\Desktop\sales_cleaner_project\Data\product_master.csv"
Clean_file = r"C:\Users\91917\Desktop\sales_cleaner_project\Data\clean_sales_sample.csv"
Log_file = "logs/cleaner_log.txt"

#Load file
df = pd.read_csv(Raw_file)
product = pd.read_csv(Product_file)

original_rows = len(df)

# remove rows missing essential fields
df = df.dropna(subset=['OrderID', 'Customer', 'Product', 'Quantity'])

# remove non-positive quantities
df = df[df['Quantity'] > 0]

# remove rows with missing status
df = df[df['Status'].notna()]

# join with product master (match on `Product`)
df = df.merge(product, on='Product', how='left')

# record counts, save to clean file
clean_rows = len(df)
df.to_csv(Clean_file, index=False)

removed_rows = original_rows - clean_rows

with open(Log_file, "a") as log:
    log.write(f"\nRun Time: {datetime.now()}")
    log.write(f"\nOriginal Rows: {original_rows}")
    log.write(f"\nClean Rows: {clean_rows}")
    log.write(f"\nRemoved Rows: {removed_rows}")
    log.write("\n---------------------------------\n")

print("Cleaning complete!")
print("Saved:", Clean_file)
print("Log updated:", Log_file)