import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

data = pd.read_csv("data/co2_data.csv")

print(data.head())

# Convert timestamp text into datetime values
data["timestamp"] = pd.to_datetime(data["timestamp"])

# Plot CO2 readings over time
plt.plot(data["timestamp"], data["co2_ppm"])
plt.gca().xaxis.set_major_locator(mdates.DayLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%a"))

plt.xlabel("Time")
plt.ylabel("CO2 (ppm)")
plt.title("CO2 Sensor Data")

plt.savefig("plots/co2_sensor_data.png")
plt.show()