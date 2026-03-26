import pandas as pd
import json
import os
import sqlite3

# 1. Clone the data if it's not already there
if not os.path.exists("pulse"):
    print("Cloning PhonePe Pulse data...")
    os.system("git clone https://github.com/PhonePe/pulse.git")

# 2. Extract Aggregated Transaction Data
path = "pulse/data/aggregated/transaction/country/india/state/"
states = os.listdir(path)
data = {'State': [], 'Year': [], 'Quarter': [], 'Transaction_type': [], 'Transaction_count': [], 'Transaction_amount': []}

for state in states:
    state_path = path + state + "/"
    years = os.listdir(state_path)
    for year in years:
        year_path = state_path + year + "/"
        for file in os.listdir(year_path):
            with open(year_path + file, 'r') as f:
                js = json.load(f)
                for i in js['data']['transactionData']:
                    data['State'].append(state)
                    data['Year'].append(int(year))
                    data['Quarter'].append(int(file.strip('.json')))
                    data['Transaction_type'].append(i['name'])
                    data['Transaction_count'].append(i['paymentInstruments'][0]['count'])
                    data['Transaction_amount'].append(i['paymentInstruments'][0]['amount'])

df_trans = pd.DataFrame(data)

# 3. Extract Aggregated User Data
path_user = "pulse/data/aggregated/user/country/india/state/"
data_user = {'State': [], 'Year': [], 'Quarter': [], 'Registered_Users': [], 'App_Opens': []}

for state in os.listdir(path_user):
    state_path = path_user + state + "/"
    for year in os.listdir(state_path):
        year_path = state_path + year + "/"
        for file in os.listdir(year_path):
            with open(year_path + file, 'r') as f:
                js = json.load(f)
                try:
                    data_user['State'].append(state)
                    data_user['Year'].append(int(year))
                    data_user['Quarter'].append(int(file.strip('.json')))
                    data_user['Registered_Users'].append(js['data']['aggregated']['registeredUsers'])
                    data_user['App_Opens'].append(js['data']['aggregated']['appOpens'])
                except: pass

df_user = pd.DataFrame(data_user)

# 4. Extract Map Transaction Data
path_map = "pulse/data/map/transaction/hover/country/india/state/"
data_map = {'State': [], 'Year': [], 'Quarter': [], 'District': [], 'Transaction_Count': [], 'Transaction_Amount': []}

for state in os.listdir(path_map):
    state_path = path_map + state + "/"
    for year in os.listdir(state_path):
        year_path = state_path + year + "/"
        for file in os.listdir(year_path):
            with open(year_path + file, 'r') as f:
                js = json.load(f)
                for i in js['data']['hoverDataList']:
                    data_map['State'].append(state)
                    data_map['Year'].append(int(year))
                    data_map['Quarter'].append(int(file.strip('.json')))
                    data_map['District'].append(i['name'].replace(' district', ''))
                    data_map['Transaction_Count'].append(i['metric'][0]['count'])
                    data_map['Transaction_Amount'].append(i['metric'][0]['amount'])

df_map = pd.DataFrame(data_map)

# 5. Create SQL Database
conn = sqlite3.connect("phonepe_pulse.db")
df_trans.to_sql('aggregated_transaction', conn, if_exists='replace', index=False)
df_user.to_sql('aggregated_user', conn, if_exists='replace', index=False)
df_map.to_sql('map_transaction', conn, if_exists='replace', index=False)
conn.close()

print("Database 'phonepe_pulse.db' created successfully!")