
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_weather_data(filename="weather_data.csv", days=365):
    """Generates synthetic weather data."""
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(days)]
    
    # Generate random temperatures with some seasonality
    np.random.seed(42)
    base_temp = 20
    seasonality = 10 * np.sin(np.linspace(0, 2 * np.pi, days))
    noise = np.random.normal(0, 3, days)
    temperatures = base_temp + seasonality + noise
    
    # Generate some other columns
    humidity = np.random.uniform(30, 90, days)
    wind_speed = np.random.exponential(5, days)
    
    data = {
        'Date': dates,
        'Temperature': temperatures,
        'Humidity': humidity,
        'WindSpeed': wind_speed
    }
    
    df = pd.DataFrame(data)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    df.to_csv(filename, index=False)
    print(f"Generated {days} days of weather data to {filename}")

if __name__ == "__main__":
    # Path relative to where script is run, assuming run from project root
    output_path = os.path.join("data", "raw", "weather_data.csv")
    generate_weather_data(output_path)
