import os
import requests

OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"
MY_LAT = 8.582676
MY_LON = 123.339237

OWM_API_KEY = os.environ.get("OWM_API_KEY")
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")


def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    telegram_response = requests.post(url, json=payload, timeout=10)
    telegram_response.raise_for_status()


weather_parameters = {
    "lat": MY_LAT,
    "lon": MY_LON,
    "appid": OWM_API_KEY,
    "cnt": 4,  # 4 forecasts x 3 hours = next 12 hours
}

weather_response = requests.get(OWM_ENDPOINT, params=weather_parameters, timeout=10)
weather_response.raise_for_status()
weather_data = weather_response.json()

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if condition_code < 700:  # codes below 700 are rain, drizzle, thunderstorm, or snow
        will_rain = True

if will_rain:
    send_telegram("Bring an umbrella! Rain is expected in the next 12 hours.")
else:
    print("No rain expected.")
