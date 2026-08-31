import pandas as pd
import joblib

model = joblib.load("models/co2_random_forest.pkl")

data = pd.read_csv("data/co2_data.csv")
data["timestamp"] = pd.to_datetime(data["timestamp"])
errors = []

for current_index in range(1000, 1010):
    latest_rows = data.iloc[current_index - 15:current_index + 1]
    latest = latest_rows.iloc[-1]

    print()
    print("Current index:", current_index)
    print("Sensor CO2:", latest["co2_ppm"])

    latest_rows = data.iloc[current_index - 15:current_index + 1]

    latest = latest_rows.iloc[-1]

    co2_now = latest["co2_ppm"]
    co2_lag_5 = latest_rows.iloc[-6]["co2_ppm"]
    co2_lag_15 = latest_rows.iloc[-16]["co2_ppm"]
    co2_change_5 = co2_now - co2_lag_5
    co2_change_15 = co2_now - co2_lag_15

    latest_time = latest["timestamp"]

    hour = latest_time.hour
    minute = latest_time.minute
    day_of_week = latest_time.dayofweek

    X_live = pd.DataFrame([{
        "co2_ppm": co2_now,
        "co2_lag_5": co2_lag_5,
        "co2_lag_15": co2_lag_15,
        "co2_change_5": co2_change_5,
        "co2_change_15": co2_change_15,
        "hour": hour,
        "minute": minute,
        "day_of_week": day_of_week
        }])

    prediction = model.predict(X_live)[0]
    actual_future = data.iloc[current_index + 15]["co2_ppm"]
    error = abs(prediction - actual_future)
    errors.append(error)
    print(f"Prediction error: {error:.2f} ppm")
    print(f"Actual CO2 15 minutes later: {actual_future:.2f} ppm")

    if prediction < 800:
        status = "Good"
    elif prediction < 1000:
        status = "Moderate"
    else:
        status = "High"


    print()
    print(f"Live CO2: {co2_now:.2f} ppm")
    print(f"Predicted CO2 in 15 minutes: {prediction:.2f} ppm")
    print(f"Status: {status}")

average_error = sum(errors) / len(errors)

print()
print(f"Average prediction error: {average_error:.2f} ppm")

print()
print(X_live)

print("Hour:", hour)
print("Minute:", minute)
print("Day of week:", day_of_week)

print("5-minute change:", co2_change_5)
print("15-minute change:", co2_change_15)

print()
print("Current CO2:", co2_now)
print("CO2 5 minutes ago:", co2_lag_5)
print("CO2 15 minutes ago:", co2_lag_15)

print(latest_rows)