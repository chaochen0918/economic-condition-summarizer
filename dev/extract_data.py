import requests
import pandas as pd
import os

url = "https://api.stlouisfed.org/fred/series/observations"
params = {
    "series_id": "UNRATE",  # Unemployment Rate
    "api_key": os.getenv("FRED_API_KEY"),
    "file_type": "json",
    "observation_start": "2010-01-01"
}

r = requests.get(url, params=params)
data = r.json()

df = pd.DataFrame(data["observations"])
df['date'] = pd.to_datetime(df["date"])
df['value'] = pd.to_numeric(df['value'], errors='coerce')