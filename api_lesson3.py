import requests

url = "https://api.open-meteo.com/v1/forecast"
cities = {
    "名古屋": (35.18, 136.91),
    "東京": (35.68, 139.69),
        "大阪": (34.69, 135.50),
}

for name, (lat, lon) in cities.items():
    params = {"latitude": lat, "longitude": lon, "current": "temperature_2m"}
    res = requests.get(url, params=params)
    temp = res.json()["current"]["temperature_2m"]
    print(name, temp)
