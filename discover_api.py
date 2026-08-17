import os
import json
import requests
 
API_KEY = os.environ["BUS_API_KEY"]
 
BASE_URL = "https://apim-public.trapezegroupazure.co.uk/edinburgh-cec-openapi/generic/v1.1"
 
HEADERS = {
    "Ocp-Apim-Subscription-Key": API_KEY
}
 
# This is the stop we already know works
ATCO_CODE = "6200206875"
 
url = f"{BASE_URL}/stops/StopEvents"
 
response = requests.get(
    url,
    headers=HEADERS,
    params={"atcoCode": ATCO_CODE},
    timeout=30,
)
 
print("Status:", response.status_code)
 
if response.status_code != 200:
    print(response.text)
    raise SystemExit(1)
 
data = response.json()
 
print("\nTop-level fields:")
print(list(data.keys()) if isinstance(data, dict) else type(data).__name__)
 
if isinstance(data, dict):
    events = data.get("events", [])
 
    print("\nNumber of events:", len(events))
 
    if events:
        print("\nFirst event:")
        print(json.dumps(events[0], indent=2, ensure_ascii=False))
 
# Save a copy of the response so we can inspect it
os.makedirs("data", exist_ok=True)
 
with open(
    "data/sample_stop_events.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
 
print("\nSaved: data/sample_stop_events.json")
