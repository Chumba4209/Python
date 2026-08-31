import numpy as np
import pandas as pd

DAYS = 7

# Generate 10 random CO2 readings
co2_readings = [450]

for i in range(DAYS * 1440 - 1):
    hour = (i / 60) % 24

    if 7 <= hour < 9:
        change = np.random.randint(0, 8)

    elif 12 <= hour < 13:
        change = np.random.randint(-5, 1)

    elif 18 <= hour < 20:
        change = -0.01 * (co2_readings[-1] - 400) + np.random.uniform(-1, 1)

    elif 22 <= hour < 24:
        change = -0.01 * (co2_readings[-1] - 420) + np.random.uniform(-1, 1)

    else:
        change = np.random.randint(-3, 4)

    new_reading = max(400, co2_readings[-1] + change)
    co2_readings.append(new_reading)

print("First 10 CO2 readings:")
print(co2_readings[:10])

# Generate timestamps, one minute apart
timestamps = pd.date_range(
    start="2026-08-10 00:00:00",
    periods=DAYS * 1440,
    freq="min"
)

print("Number of timestamps:", len(timestamps))
print("Number of CO2 readings:", len(co2_readings))

# Combine timestamps and CO2 readings into a table
data = pd.DataFrame({
    "timestamp": timestamps,
    "co2_ppm": co2_readings
})

print("\nSensor Data:")
print(data.head(10))

data.to_csv("data/co2_data.csv", index=False)

print("\nData saved to data/synthetic_co2.csv")