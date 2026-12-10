import pandas as pd
import joblib

print("FUTURE SALES PREDICTION")

# Load model
saved = joblib.load("models/sales_model.pkl")
model = saved["model"]
features = saved["features"]

# Load daily sales history
data = pd.read_csv("output/daily_sales.csv")
data["Order Date"] = pd.to_datetime(data["Order Date"])

sales_history = data["Sales"].astype(float).tolist()
last_date = data["Order Date"].max()

forecast_results = []

# Predict next 30 days
for i in range(1, 31):
    future_date = last_date + pd.Timedelta(days=i)

    row = {
        "day": future_date.day,
        "month": future_date.month,
        "dayofweek": future_date.dayofweek,
        "dayofyear": future_date.dayofyear,
        "year": future_date.year,
        "lag_1": sales_history[-1],
        "lag_7": sales_history[-7],
        "lag_14": sales_history[-14],
        "lag_28": sales_history[-28],
        "rolling_mean_7": sum(sales_history[-7:]) / 7,
        "rolling_mean_28": sum(sales_history[-28:]) / 28
    }

    input_data = pd.DataFrame([row])[features]

    prediction = model.predict(input_data)[0]
    prediction = max(0, prediction)

    forecast_results.append({
        "Date": future_date,
        "Predicted_Sales": round(prediction, 2)
    })

    # Add prediction to history for the next day
    sales_history.append(prediction)

# Save forecast
forecast = pd.DataFrame(forecast_results)
forecast.to_csv("output/next_30_days_forecast.csv", index=False)

print("\nNEXT 30 DAYS SALES FORECAST")
print(forecast)

print("\nTotal Predicted Sales:")
print(round(forecast["Predicted_Sales"].sum(), 2))

print("\nFORECAST COMPLETED!")
print("Saved: output/next_30_days_forecast.csv")
