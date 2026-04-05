import pandas as pd
df = pd.read_csv('obd_log.csv')
df = df.dropna()

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df.set_index('Timestamp', inplace=True)