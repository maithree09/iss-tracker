import requests

# Get current ISS location
response = requests.get("http://api.open-notify.org/iss-now.json")
data = response.json()

latitude = data['iss_position']['latitude']
longitude = data['iss_position']['longitude']

print("🛰️  The ISS is currently at:")
print(f"   Latitude:  {latitude}")
print(f"   Longitude: {longitude}")
print(f"\nView it on a map: https://www.google.com/maps?q={latitude},{longitude}")
import time

print("\n🌍 Tracking ISS live (updates every 5 seconds, press Ctrl+C to stop)...\n")

while True:
    response = requests.get("http://api.open-notify.org/iss-now.json")
    data = response.json()
    lat = data['iss_position']['latitude']
    lon = data['iss_position']['longitude']
    print(f"Lat: {lat}, Lon: {lon}")
    time.sleep(5)