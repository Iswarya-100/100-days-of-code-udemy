import requests
from twilio.rest import Client
import os

api_key = os.environ.get("OWM_API_KEY")
account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
api_secret = os.environ.get("TWILLIO_API_SECRET")
ph = "+12407592662"

params = {
    "q" : "Chidambaram,IN",
    "cnt" : 4,
    "appid" : api_key
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast", params=params)
response.raise_for_status()
weather_data = response.json()
# https://api.openweathermap.org/data/2.5/forecast?q=Chidambaram,IN&appid=4280e3d87bc756955d05d5eebfbf8100

will_rain = False
for i in [0, 1, 2, 3]:
    if weather_data["list"][i]["weather"][0]["id"] < 700:
        will_rain = True


if will_rain:
    client = Client(account_sid, api_secret)
    message = client.messages.create(
        body="It is going to rain. Bring an Umbrella ☔",
        from_=ph,
        to="+91 9487453095",
    )
    print("rain alert sent")