import requests, os, json, datetime
end = datetime.datetime.utcnow()
start = end - datetime.timedelta(days=7)
BASE = "https://data.city.gov/resource/xxx.json"  # << replace with your city's endpoint
params = {
    "$where": f"created_date between '{start.isoformat()}' and '{end.isoformat()}'",
    "$limit": 50000
}
r = requests.get(BASE, params=params, headers={"X-App-Token": os.getenv("SOCRATA_TOKEN","")})
r.raise_for_status()
data = r.json()
open("data/raw/311/311_week.json","w").write(json.dumps(data))
print("saved", len(data))
