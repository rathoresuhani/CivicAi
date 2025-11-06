import requests

def get_address_from_coordinates(lat: float, lon: float) -> str:
    url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lon}"
    response = requests.get(url, headers={"User-Agent": "CivicAI-App"})
    
    if response.status_code == 200:
        data = response.json()
        return data.get("display_name", "Address not found")
    else:
        return "Address lookup failed"

