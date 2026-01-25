import requests
import csv

def fetch_hourly_weather(latitude, longitude, start_date, end_date):
    url = "https://archive-api.open-meteo.com/v1/archive"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": [
            "temperature_2m",
            "apparent_temperature",
            "precipitation",
            "rain",
            "snowfall",
            "wind_speed_10m"
        ],
        "timezone": "auto"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()


def save_hourly_to_csv(data, filename):
    hourly = data["hourly"]

    headers = [
        "date",
        "hour",
        "temperature_2m",
        "apparent_temperature",
        "precipitation",
        "rain",
        "snowfall",
        "wind_speed_10m"
    ]

    rows = []
    for i, timestamp in enumerate(hourly["time"]):
        date, hour = timestamp.split("T")
        rows.append([
            date,
            hour,
            hourly["temperature_2m"][i],
            hourly["apparent_temperature"][i],
            hourly["precipitation"][i],
            hourly["rain"][i],
            hourly["snowfall"][i],
            hourly["wind_speed_10m"][i]
        ])

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


if __name__ == "__main__":
    # Example: Ann Arbor, MI
    lat = 41.4730
    lon = -87.0611

    data = fetch_hourly_weather(
        latitude=lat,
        longitude=lon,
        start_date="2024-01-11",
        end_date="2026-01-10"
    )

    save_hourly_to_csv(data, "updated-hourly_weather_valpo_2024-26.csv")

    print("Hourly CSV with separate date and hour saved successfully.")
