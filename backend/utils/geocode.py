import requests

def get_address_from_coords(lat, lon):
    url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lon}"
    response = requests.get(url, headers={"User-Agent": "CivicAI-App"})
    data = response.json()
    return data.get("display_name", "Unknown Location")
