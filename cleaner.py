from pandas._typing import Axis
import pandas as pd
import requests
df = pd.read_csv('obd_log.csv')
df = df.dropna()

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df.set_index('Timestamp', inplace=True)

#create a new datafram to avoid using all our api calls
weather_df = df.resample('10T').mean()

def get_weather(lat, lon, timestamp):
    url = f'http://api.openweathermap.org/data/2.5/onecall/timemachine?lat={lat}&lon={lon}&dt={timestamp}&appid=abc123dummykey'
    response = requests.get(url)
    return response.json()

weather_df['Weather_Data'] = weather_df.apply(lambda row: get_weather(row['lat'], row['lon'], int(row.name.timestamp())), axis=1)