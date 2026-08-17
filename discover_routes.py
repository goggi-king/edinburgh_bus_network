import requests
import json
import os
 
# ============================================================
# EDINBURGH ARCGIS SOURCES
# ============================================================
 
ROUTES_URL = (
    "https://services-eu1.arcgis.com/"
    "wdkaMMi37JKIwKkl/ArcGIS/rest/services/"
    "EdinburghBusRoutesView/FeatureServer/0/query"
)
 
STOPS_URL = (
    "https://services-eu1.arcgis.com/"
    "wdkaMMi37JKIwKkl/ArcGIS/rest/services/"
    "EdinburghBusStops_View/FeatureServer/0/query"
)
 
# ============================================================
# QUERY FUNCTION
# ============================================================
 
def download_layer(url, name):
 
    print("\n======================================")
    print("Downloading:", name)
    print("======================================")
 
    params = {
        "where": "1=1",
        "outFields": "*",
        "returnGeometry": "true",
        "f": "geojson"
    }
 
    response = requests.get(
        url,
        params=params,
        timeout=60
    )
 
    print("Status:", response.status_code)
 
    if response.status_code != 200:
        print(response.text)
        return None
 
    data = response.json()
 
    print(
        "Features:",
        len(data.get("features", []))
    )
 
    return data
 
 
# ============================================================
# DOWNLOAD ROUTES
# ============================================================
 
routes = download_layer(
    ROUTES_URL,
    "Edinburgh bus routes"
)
 
# ============================================================
# DOWNLOAD STOPS
# ============================================================
 
stops = download_layer(
    STOPS_URL,
    "Edinburgh bus stops"
)
 
# ============================================================
# SAVE DATA
# ============================================================
 
os.makedirs("data", exist_ok=True)
 
if routes:
 
    with open(
        "data/routes.geojson",
        "w",
        encoding="utf-8"
    ) as f:
 
        json.dump(
            routes,
            f,
            indent=2,
            ensure_ascii=False
        )
 
    print("Saved: data/routes.geojson")
 
 
if stops:
 
    with open(
        "data/stops.geojson",
        "w",
        encoding="utf-8"
    ) as f:
 
        json.dump(
            stops,
            f,
            indent=2,
            ensure_ascii=False
        )
 
    print("Saved: data/stops.geojson")
 
 
# ============================================================
# SHOW ROUTE FIELDS
# ============================================================
 
if routes and routes.get("features"):
 
    first = routes["features"][0]
 
    print("\nROUTE FIELDS:")
    print(
        list(
            first.get("properties", {}).keys()
        )
    )
 
    print("\nFIRST ROUTE:")
    print(
        json.dumps(
            first.get("properties", {}),
            indent=2,
            ensure_ascii=False
        )
    )
 
 
# ============================================================
# SHOW STOP FIELDS
# ============================================================
 
if stops and stops.get("features"):
 
    first = stops["features"][0]
 
    print("\nSTOP FIELDS:")
    print(
        list(
            first.get("properties", {}).keys()
        )
    )
 
    print("\nFIRST STOP:")
    print(
        json.dumps(
            first.get("properties", {}),
            indent=2,
            ensure_ascii=False
        )
    )
