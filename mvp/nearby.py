import math
import time
import requests
import pandas as pd

HEADERS = {"User-Agent": "ClearPath student demo (Ironhack capstone)"}
NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

# What we search for on OpenStreetMap
PLACE_TYPES = {
    "🏥 Hospital": "hospital",
    "🩺 Doctor": "doctors",
    "💊 Pharmacy": "pharmacy",
    "🏫 School": "school",
    "🧸 Kita": "kindergarten",
    "🛒 Supermarket": "supermarket",
    "👮 Police": "police",
}


# Step 1: postcode or city -> location (latitude, longitude)
def find_location(place):
    response = requests.get(
        NOMINATIM_URL,
        params={"q": place, "format": "json", "limit": 1, "countrycodes": "de"},
        headers=HEADERS,
        timeout=10,
    )
    response.raise_for_status()
    results = response.json()
    if not results:
        return None
    return float(results[0]["lat"]), float(results[0]["lon"])


# Distance between two points in km
def distance_km(lat1, lon1, lat2, lon2):
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2
         + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2)
    return 6371 * 2 * math.asin(math.sqrt(a))


# German address format: "Chausseestraße 42, 10115"
def german_address(address):
    street = f"{address.get('road', '')} {address.get('house_number', '')}".strip()
    postcode = address.get("postcode", "")
    return ", ".join(part for part in [street, postcode] if part)


# Step 2: find places of one type in a box of about 2 km around the location
def find_places(lat, lon, search_word):
    time.sleep(1)  # OpenStreetMap rule: max 1 request per second
    box = f"{lon - 0.03},{lat + 0.018},{lon + 0.03},{lat - 0.018}"
    response = requests.get(
        NOMINATIM_URL,
        params={"q": search_word, "format": "json", "limit": 20, "addressdetails": 1,
                "viewbox": box, "bounded": 1, "countrycodes": "de"},
        headers=HEADERS,
        timeout=15,
    )
    response.raise_for_status()

    rows = []
    for item in response.json():
        place_lat, place_lon = float(item["lat"]), float(item["lon"])
        rows.append({
            "name": item.get("name") or item["display_name"].split(", ")[0],
            "address": german_address(item.get("address", {})),
            "distance (km)": round(distance_km(lat, lon, place_lat, place_lon), 1),
            "lat": place_lat,
            "lon": place_lon,
        })

    places = pd.DataFrame(rows)
    if not places.empty:
        places = places.sort_values("distance (km)").head(10)
    return places