import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="Sales Forecasting Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Forecasting Dashboard")
st.write("Sales Analysis and Future Sales Prediction")

# Make sure the pipeline has been run
required_files = [
    "output/cleaned_sales.csv",
    "output/daily_sales.csv",
    "output/monthly_sales.csv",
    "output/next_30_days_forecast.csv",
    "models/sales_model.pkl",
]
missing = [f for f in required_files if not os.path.exists(f)]
if missing:
    st.error(
        "Some project files are missing: " + ", ".join(missing)
        + ". Run the scripts 01 to 06 first (or run_all.py)."
    )
    st.stop()

# Load data and model
data = pd.read_csv("output/cleaned_sales.csv")
daily = pd.read_csv("output/daily_sales.csv")
monthly = pd.read_csv("output/monthly_sales.csv")
forecast = pd.read_csv("output/next_30_days_forecast.csv")

saved = joblib.load("models/sales_model.pkl")
model = saved["model"]
features = saved["features"]

# Dashboard metrics
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Revenue", f"${data['Sales'].sum():,.2f}")

with col2:
    st.metric("Total Orders", len(data))

with col3:
    st.metric("Total Quantity", int(data["Quantity"].sum()))

with col4:
    st.metric("Total Profit", f"${data['Profit'].sum():,.2f}")

st.divider()

# Dataset
st.subheader("Sales Dataset")
st.dataframe(data.head(20), use_container_width=True)

# Monthly sales
st.subheader("Monthly Sales")
st.line_chart(
    monthly.set_index("Month")["Sales"]
)

# Category analysis
st.subheader("Category-wise Sales")
category_sales = data.groupby("Category")["Sales"].sum()
st.bar_chart(category_sales)

# Region analysis
st.subheader("Region-wise Sales")
region_sales = data.groupby("Region")["Sales"].sum()
st.bar_chart(region_sales)

# Generated graphs
st.subheader("Sales Visualizations")

graph_files = [
    ("Daily Sales", "graphs/daily_sales.png"),
    ("Monthly Sales", "graphs/monthly_sales.png"),
    ("Category Sales", "graphs/category_sales.png"),
    ("Region Sales", "graphs/region_sales.png"),
    ("Sales Trend", "graphs/sales_trend.png")
]

for title, path in graph_files:
    if os.path.exists(path):
        st.write(title)
        st.image(path, use_container_width=True)

# Future forecast
st.divider()
st.subheader("Next 30 Days Sales Forecast")

forecast["Date"] = pd.to_datetime(forecast["Date"])

st.line_chart(
    forecast.set_index("Date")["Predicted_Sales"]
)

st.metric(
    "Total Predicted Sales (30 Days)",
    f"${forecast['Predicted_Sales'].sum():,.2f}"
)

st.dataframe(forecast, use_container_width=True)

# Custom forecast
st.divider()
st.subheader("Predict Next 30 Days Again")

if st.button("Generate Forecast"):
    history = daily["Sales"].astype(float).tolist()
    last_date = pd.to_datetime(daily["Order Date"]).max()

    results = []

    for i in range(1, 31):
        future_date = last_date + pd.Timedelta(days=i)

        row = {
            "day": future_date.day,
            "month": future_date.month,
            "dayofweek": future_date.dayofweek,
            "dayofyear": future_date.dayofyear,
            "year": future_date.year,
            "lag_1": history[-1],
            "lag_7": history[-7],
            "lag_14": history[-14],
            "lag_28": history[-28],
            "rolling_mean_7": sum(history[-7:]) / 7,
            "rolling_mean_28": sum(history[-28:]) / 28
        }

        input_data = pd.DataFrame([row])[features]
        prediction = max(0, model.predict(input_data)[0])

        results.append({
            "Date": future_date,
            "Predicted_Sales": round(prediction, 2)
        })

        history.append(prediction)

    result_df = pd.DataFrame(results)

    st.success("Forecast generated successfully!")
    st.dataframe(result_df, use_container_width=True)
    st.line_chart(
        result_df.set_index("Date")["Predicted_Sales"]
    )

    st.download_button(
        "Download Forecast CSV",
        result_df.to_csv(index=False),
        file_name="sales_forecast.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "Sales Forecasting Project | Python | Pandas | "
    "Scikit-learn | Streamlit"
)

st.caption(
    "Forecasts are estimates based on historical data, "
    "not guaranteed future sales."
)
