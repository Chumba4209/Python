import pandas as pd

data = pd.read_csv("data/co2_data.csv")
data["timestamp"] = pd.to_datetime(data["timestamp"])
data["hour"] = data["timestamp"].dt.hour
data["minute"] = data["timestamp"].dt.minute
data["day_of_week"] = data["timestamp"].dt.dayofweek
data["co2_lag_30"] = data["co2_ppm"].shift(30)
data["co2_lag_5"] = data["co2_ppm"].shift(5)
data["co2_lag_15"] = data["co2_ppm"].shift(15)
data["co2_change_15"] = data["co2_ppm"] - data["co2_lag_15"]
data["co2_change_5"] = data["co2_ppm"] - data["co2_lag_5"]
data["co2_future"] = data["co2_ppm"].shift(-15)
data = data.dropna()

X = data[["co2_ppm", "co2_lag_5", "co2_lag_15", "co2_change_5", "co2_change_15", "hour", "minute", "day_of_week"]]

y = data["co2_future"]


print(data.head(10))
print()
print("Rows:", len(data))

print()
print("Last 20 rows:")
print(data.tail(20))
data.to_csv("data/prepared_co2.csv", index=False)

print()
print("Prepared data saved to data/prepared_co2.csv")

print()
print("Input features:")
print(X.head())

print()
print("Prediction target:")
print(y.head())