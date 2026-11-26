import requests  # Lets Python call APIs

city = input("Enter a city or place: ")  # Ask for a location
place_response = requests.get(
    "https://geocoding-api.open-meteo.com/v1/search",
    params={"name": city, "count": 1}, timeout=10
)  # Search for its coordinates
place_response.raise_for_status()  # Report a failed request
places = place_response.json().get("results", [])  # Read matching places

if not places:  # Handle a name the API cannot find
    print("Place not found. Try a more specific name.")
else:
    place = places[0]  # Use the first match
    weather_response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m"}, timeout=10
    )  # Request weather at those coordinates
    weather_response.raise_for_status()  # Report a failed request
    current = weather_response.json()["current"]  # Read current weather
    print(f"{place['name']}: {current['temperature_2m']} °C")