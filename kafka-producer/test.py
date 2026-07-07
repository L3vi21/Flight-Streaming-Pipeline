import requests
import json

response = requests.get('https://opensky-network.org/api/states/all')

if response.status_code == 200:
    
    data = response.json()
    
    first_flight = data.get('states')[0]
    
    print(f"First flight data: {first_flight}")
    
    print("\n--- Parsed Flight Data ---")
    print(f"ICAO24 ID: {first_flight[0]}")
    print(f"Callsign: {first_flight[1].strip()}")
    print(f"Country: {first_flight[2]}")
    print(f"Longitude: {first_flight[5]}")
    print(f"Latitude: {first_flight[6]}")
    print(f"Altitude (m): {first_flight[7]}")
else:
    print(f"Failed to connect. Status Code: {response.status_code}")
    
    