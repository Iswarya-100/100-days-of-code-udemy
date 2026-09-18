import requests
from datetime import datetime

MY_LAT = 20.593684
MY_LNG = 78.96288

parameters = {
    "lat" : MY_LAT,
    "lng" : MY_LNG,
    "formatted" : 0
}

response = requests.get("https://api.sunrise-sunset.org/json", parameters)
response.raise_for_status()

data = response.json()

sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]

now = datetime.now().hour

print(sunrise)
print(sunset)
print(now)
