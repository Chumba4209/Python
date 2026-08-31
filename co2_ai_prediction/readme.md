# AI-Based Indoor CO₂ Prediction

This project explores the use of machine learning to predict future indoor CO₂ levels from time-series sensor readings.

The system uses one week of CO₂ readings sampled at one-minute intervals. The data represents changing indoor conditions throughout the day, including periods of activity and reduced occupancy.

## Objective

The goal is to predict the indoor CO₂ concentration **15 minutes into the future**, allowing changes in air quality to be identified before they occur.

## How It Works

The project processes historical CO₂ readings and creates features including:

- Current CO₂ concentration
- CO₂ concentration 5 minutes ago
- CO₂ concentration 15 minutes ago
- Recent 5-minute and 15-minute CO₂ trends
- Time of day
- Day of the week

A **Random Forest regression model** is trained using these features to forecast the CO₂ concentration 15 minutes ahead.

## Live Prediction

The project also includes a live prediction pipeline that processes readings sequentially, maintains the recent CO₂ history, and generates a new 15-minute forecast as each reading arrives.

For testing and evaluation, predictions can be compared with the recorded CO₂ concentration 15 minutes later to calculate prediction error.

## Project Structure

- `data/` – CO₂ datasets and prepared training data
- `models/` – Trained machine-learning model
- `plots/` – Data and prediction visualizations
- `src/` – Data processing, training, prediction, and live prediction scripts

## Technology

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Random Forest Regression

## Future Development

The prediction pipeline is designed to be extended to receive live CO₂ measurements from IoT sensor nodes, allowing the trained model to provide real-time indoor CO₂ forecasts.