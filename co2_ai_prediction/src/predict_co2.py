import pandas as pd
import joblib

model = joblib.load("models/co2_random_forest.pkl")
data = pd.read_csv("data/prepared_co2.csv")
latest = data.iloc[-1]

X_latest = pd.DataFrame([{
    "co2_ppm": latest["co2_ppm"],
    "co2_lag_5": latest["co2_lag_5"],
    "co2_lag_15": latest["co2_lag_15"],
    "co2_change_5": latest["co2_change_5"],
    "co2_change_15": latest["co2_change_15"],
    "hour": latest["hour"],
    "minute": latest["minute"],
    "day_of_week": latest["day_of_week"]
}])


prediction = model.predict(X_latest)

predicted_co2 = prediction[0]

if predicted_co2 < 800:
    status = "Good"
elif predicted_co2 < 1000:
    status = "Moderate"
else:
    status = "High"

print()
print(f"Current CO2: {latest['co2_ppm']:.2f} ppm")
print(f"Predicted CO2 in 15 minutes: {predicted_co2:.2f} ppm")
print(f"Status: {status}")



