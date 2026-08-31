import pandas as pd
import matplotlib.pyplot as plt
import joblib

data = pd.read_csv("data/prepared_co2.csv")
data["timestamp"] = pd.to_datetime(data["timestamp"])
model = joblib.load("models/co2_random_forest.pkl")
X = data[[
    "co2_ppm",
    "co2_lag_5",
    "co2_lag_15",
    "co2_change_5",
    "co2_change_15",
    "hour",
    "minute",
    "day_of_week"
]]

predictions = model.predict(X)

test_start = int(len(data) * 0.8)

test_data = data.iloc[test_start:]
test_predictions = predictions[test_start:]

print("Test rows:", len(test_data))
print("Test predictions:", len(test_predictions))

plt.figure(figsize=(12, 6))

plt.plot(
    test_data["timestamp"],
    test_data["co2_future"],
    label="Actual CO2"
)

plt.plot(
    test_data["timestamp"],
    test_predictions,
    label="Predicted CO2"
)

plt.xlabel("Time")
plt.ylabel("CO2 (ppm)")
plt.title("Actual vs Predicted CO2")
plt.legend()

plt.tight_layout()
plt.savefig("plots/co2_actual_vs_predicted.png")
plt.show()


print(predictions[:10])

print("Model loaded successfully!")



print(data.head())

