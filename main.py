import requests
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

city_name = "city_name_here"
latitude = "latitude_here"
longtitude = "longtitude_here"


# Weekly Weather Chart
def create_weekly_weather_chart(latitude, longtitude, city_name):
    today = datetime.now()
    week_ago = today - timedelta(days=7)

    start_date = week_ago.strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")

    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longtitude}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

    response = requests.get(url)
    data = response.json()

    daily_data = data["daily"]

    df = pd.DataFrame(
        {
            "date": daily_data["time"],
            "max_temp": daily_data["temperature_2m_max"],
            "min_temp": daily_data["temperature_2m_min"],
        }
    )

    df["date"] = pd.to_datetime(df["date"])

    plt.figure("Weekly", figsize=(10, 6))
    plt.plot(df["date"], df["max_temp"], marker="o", label="Max Temp")
    plt.plot(df["date"], df["min_temp"], marker="o", label="Min Temp")

    plt.xlabel("Date")
    plt.ylabel("Tempreture (°C)")
    plt.title(f"{city_name} Weather - Past 7 Days")
    plt.legend()

    plt.xticks(rotation=90)
    plt.tight_layout()

    plt.savefig(f"{city_name}-weekly-weather-chart.png")
    plt.show()


# Daily Weather Chart
def create_daily_weather_chart(latitude, longtitude, city_name):
    today = datetime.now()
    today = today.strftime("%Y-%m-%d")
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longtitude}&start_date={today}&end_date={today}&hourly=temperature_2m"

    response = requests.get(url)
    data = response.json()

    hourly_data = data["hourly"]

    df = pd.DataFrame(
        {
            "time": hourly_data["time"],
            "temp": hourly_data["temperature_2m"],
        }
    )

    df["time"] = pd.to_datetime(df["time"])

    plt.figure("Daily", figsize=(10, 6))
    plt.plot(df["time"], df["temp"], marker="o", label="Temp")
    plt.gca().xaxis.set_major_locator(mdates.HourLocator(interval=1))
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))

    plt.xlabel("Hour")
    plt.ylabel("Tempreture (°C)")
    plt.title(f"{city_name} Weather - Today")
    plt.legend()

    plt.xticks(rotation=90)
    plt.tight_layout()

    plt.savefig(f"{city_name}-daily-weather-chart.png")
    plt.show()


# Function calls
create_weekly_weather_chart(latitude, longtitude, city_name)
create_daily_weather_chart(latitude, longtitude, city_name)
