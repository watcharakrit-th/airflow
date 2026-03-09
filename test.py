

import pandas as pd
import requests

API = "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=52.52&longitude=13.41&hourly=pm10,pm2_5&carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone,european_aqi,us_aqi&timezone=UTC"

response = requests.get(API)
response.raise_for_status()

data = response.json()
hourly_data = data.get("hourly", {})
df = pd.DataFrame(hourly_data)
df["time"] = pd.to_datetime(df["time"])

print(df)