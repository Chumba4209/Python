import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
import joblib

data = pd.read_csv("data/prepared_co2.csv")

X = data[["co2_ppm", "co2_lag_5", "co2_lag_15", "co2_change_5", "co2_change_15", "hour", "minute", "day_of_week"]]
y = data["co2_future"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    shuffle=False
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

joblib.dump(model, "models/co2_random_forest.pkl")

predictions = model.predict(X_test)

baseline_predictions = X_test["co2_ppm"]

baseline_mae = mean_absolute_error(y_test, baseline_predictions)

print()
print("Baseline MAE:", baseline_mae)

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(mean_squared_error(y_test, predictions))

r2 = r2_score(y_test, predictions)

print("R2 Score:", r2)

print("Root Mean Squared Error:", rmse)

print()
print("Mean Absolute Error:", mae)

print()
print("First 10 predictions:")
print(predictions[:10])

print()
print("First 10 actual values:")
print(y_test.head(10).values)

print()
print("Model training complete!")

print(data.head())
print()
print("Rows available for training:", len(data))

print()
print("X shape:", X.shape)
print("y shape:", y.shape)

print()
print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))