import pandas as pd
import sqlite3

# 1. Connect to the local database file
connection = sqlite3.connect("phonepe_pulse.db")

# 2. Read each CSV and save it as a table in the database
# We use 'replace' so it overwrites any empty tables
try:
    pd.read_csv('Agg_Trans.csv').to_sql('aggregated_transaction', connection, if_exists='replace', index=False)
    pd.read_csv('Agg_User.csv').to_sql('aggregated_user', connection, if_exists='replace', index=False)
    pd.read_csv('Map_Trans.csv').to_sql('map_transaction', connection, if_exists='replace', index=False)
    pd.read_csv('Map_User.csv').to_sql('map_user', connection, if_exists='replace', index=False)
    pd.read_csv('Top_Trans.csv').to_sql('top_transaction', connection, if_exists='replace', index=False)
    
    connection.commit()
    print("✅ Success! All tables created in phonepe_pulse.db from local CSV files.")
except Exception as e:
    print(f"❌ Error: {e}")
finally:
    connection.close()