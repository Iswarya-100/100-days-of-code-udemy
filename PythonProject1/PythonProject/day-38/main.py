# Workout Tracking using Google Sheets
import requests

APP_ID = "app_ef677aab56d649ddb748e4c7"
APP_KEY = "nix_live_rY5ygYz08QE5NEYF40xCQTaiA0D6MZvs"

url = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"

headers = {"x-app-id" : APP_ID,
           "x-app-key" : APP_KEY
}
user_params = {
    "query" : "swam for 1 hour"
}

response = requests.post(url, json=user_params, headers=headers)
print(response.text)