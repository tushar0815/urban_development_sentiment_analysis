import pandas as pd
from geopy.geocoders import Nominatim

df = pd.read_json("data/raw/311/311_week.json")
# Example columns, adapt to dataset column names
df['created_at'] = pd.to_datetime(df.get('created_date', df.columns[0]), utc=True)
df = df.drop_duplicates(subset=['service_request_id'])
# ensure lat/lon columns exist
if 'latitude' not in df.columns or 'longitude' not in df.columns:
    df['latitude'] = None
    df['longitude'] = None

geo = Nominatim(user_agent="urban_analytics_example", timeout=10)
missing = df[df['latitude'].isnull() | df['longitude'].isnull()]
for idx,row in missing.iterrows():
    addr = row.get('address') or row.get('street_address') or None
    if not addr: continue
    try:
        loc = geo.geocode(addr)
        if loc:
            df.at[idx,'latitude'] = loc.latitude
            df.at[idx,'longitude'] = loc.longitude
    except Exception as e:
        print("geocode error", e)

df.to_json("data/processed/service_requests_clean.json", orient="records", date_format='iso')
print("saved cleaned file")
