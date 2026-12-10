import pandas as pd
import numpy as np
import joblib
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

print("SALES MODEL TRAINING")

# Load daily sales
data = pd.read_csv("output/daily_sales.csv")
data["Order Date"] = pd.to_datetime(data["Order Date"])
data = data.sort_values("Order Date").reset_index(drop=True)

# Create date features
data["day"] = data["Order Date"].dt.day
data["month"] = data["Order Date"].dt.month
data["dayofweek"] = data["Order Date"].dt.dayofweek
data["dayofyear"] = data["Order Date"].dt.dayofyear
data["year"] = data["Order Date"].dt.year

# Create previous sales features
data["lag_1"] = data["Sales"].shift(1)
data["lag_7"] = data["Sales"].shift(7)
data["lag_14"] = data["Sales"].shift(14)
data["lag_28"] = data["Sales"].shift(28)
data["rolling_mean_7"] = data["Sales"].shift(1).rolling(7).mean()
data["rolling_mean_28"] = data["Sales"].shift(1).rolling(28).mean()

features = [
    "day",
    "month",
    "dayofweek",
    "dayofyear",
    "year",
    "lag_1",
    "lag_7",
    "lag_14",
    "lag_28",
    "rolling_mean_7",
    "rolling_mean_28"
]

data = data.dropna().reset_index(drop=True)

X = data[features]
y = data["Sales"]

# Chronological split: do not shuffle time-series data
split_index = int(len(data) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]
y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

# Create and train model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

print("\nTraining Model...")
model.fit(X_train, y_train)

# Test predictions
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\nMODEL EVALUATION")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 3))

# Save model and features
os.makedirs("models", exist_ok=True)

joblib.dump(
    {"model": model, "features": features},
    "models/sales_model.pkl"
)

print("\nMODEL SAVED SUCCESSFULLY!")
print("Location: models/sales_model.pkl")
