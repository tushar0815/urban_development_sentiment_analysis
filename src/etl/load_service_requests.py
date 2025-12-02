import json
import pandas as pd
from utils.db import engine

df = pd.read_json("data/processed/service_requests_clean.json")
# rename columns to table columns: id, created_at, resolved_at, category, lat, lon, text, status, raw
df['id'] = df['service_request_id']
df = df[['id','created_at','resolved_at','service_name','latitude','longitude','status','raw']]
df = df.rename(columns={'service_name':'category','latitude':'lat','longitude':'lon'})
df.to_sql('service_requests', engine, if_exists='append', index=False, method='multi')
print("loaded to DB")
