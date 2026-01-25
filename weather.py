import requests
import csv

def fetch_historical_weather(
    latitude,
    longitude,
    start_date,
    end_date
):
    url = "https://archive-api.open-meteo.com/v1/archive"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "apparent_temperature_max",
            "apparent_temperature_min",
            "precipitation_sum",
            "precipitation_hours",
            "wind_speed_10m_max"
        ],
        "timezone": "auto"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()


def save_daily_to_csv(data, filename):
    daily = data["daily"]

    headers = [
        "date",
        "temp_max",
        "temp_min",
        "apparent_temp_max",
        "apparent_temp_min",
        "precipitation_sum",
        "precipitation_hours",
        "wind_speed_max"
    ]

    rows = zip(
        daily["time"],
        daily["temperature_2m_max"],
        daily["temperature_2m_min"],
        daily["apparent_temperature_max"],
        daily["apparent_temperature_min"],
        daily["precipitation_sum"],
        daily["precipitation_hours"],
        daily["wind_speed_10m_max"]
    )

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


if __name__ == "__main__":
    # valpo, in
    lat = 41.4730
    lon = -87.0611

    data = fetch_historical_weather(
        latitude=lat,
        longitude=lon,
        start_date="2024-01-11",
        end_date="2026-01-10"
    )

    save_daily_to_csv(data, "daily_weather_valpo_2024-26.csv")

    print("CSV saved successfully.")
