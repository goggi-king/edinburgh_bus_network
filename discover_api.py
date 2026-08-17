import os
import requests
 
API_KEY = os.environ["BUS_API_KEY"]
 
BASE_URL = "https://apim-public.trapezegroupazure.co.uk/edinburgh-cec-openapi/generic/v1.1"
 
HEADERS = {
    "Ocp-Apim-Subscription-Key": API_KEY
}
 
ATCO_CODE = "6200206875"
 
# First get the live events
url = f"{BASE_URL}/stops/StopEvents"
 
response = requests.get(
    url,
    headers=HEADERS,
    params={"atcoCode": ATCO_CODE},
    timeout=30
)
 
print("StopEvents status:", response.status_code)
 
if response.status_code != 200:
    print(response.text)
    raise SystemExit(1)
 
data = response.json()
 
events = data.get("events", [])
 
print("Events found:", len(events))
 
# Show the journeys we discovered
for event in events:
    journey = event.get("journey", {})
 
    print(
        event.get("publicservicename"),
        "|",
        event.get("destination"),
        "|",
        journey.get("id"),
        "| visit",
        event.get("visitnumber")
    )
 
# Test likely journey endpoint patterns
journey_id = events[0]["journey"]["id"]
 
test_urls = [
    f"{BASE_URL}/journeys/{journey_id}",
    f"{BASE_URL}/journey/{journey_id}",
    f"{BASE_URL}/VehicleJourneys/{journey_id}",
    f"{BASE_URL}/vehiclejourneys/{journey_id}"
]
 
for test_url in test_urls:
 
    print("\nTesting:", test_url)
 
    r = requests.get(
        test_url,
        headers=HEADERS,
        timeout=30
    )
 
    print("Status:", r.status_code)
 
    if r.status_code == 200:
        print(r.text[:2000])
 
