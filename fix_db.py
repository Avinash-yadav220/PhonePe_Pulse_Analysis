import pandas as pd
import sqlite3
import os

# 1. Connect to the local database
connection = sqlite3.connect("phonepe_pulse.db")

# 2. List of files we need to load
files_to_load = {
    'Agg_Trans.csv': 'aggregated_transaction',
    'Agg_User.csv': 'aggregated_user',
    'Map_Trans.csv': 'map_transaction',
    'Map_User.csv': 'map_user',
    'Top_Trans.csv': 'top_transaction'
}

print("--- Starting Database Population ---")

for file_name, table_name in files_to_load.items():
    if os.path.exists(file_name):
        try:
            # Read CSV and write to SQL
            df = pd.read_csv(file_name)
            df.to_sql(table_name, connection, if_exists='replace', index=False)
            print(f"✅ Successfully loaded {file_name} into table '{table_name}'")
        except Exception as e:
            print(f"❌ Error loading {file_name}: {e}")
    else:
        print(f"⚠️ Warning: {file_name} not found in this folder!")

connection.commit()
connection.close()
print("--- Database is now ready! ---")