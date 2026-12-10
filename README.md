# Sales Forecasting System

## Project Description

This project analyzes historical sales data and predicts future sales using Machine Learning.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

## Project Features

- Sales Data Cleaning
- Exploratory Data Analysis
- Sales Visualization
- Machine Learning Model Training
- 30-Day Sales Forecasting
- Interactive Streamlit Dashboard

## How to Run

1. Install the required libraries:

   ```
   python -m pip install -r requirements.txt
   ```

2. Add `sales_data.csv` to the `dataset` folder.
   - The zip ships with a **synthetic sample dataset** so the project runs immediately.
   - For the real project, download the *Sample Superstore* dataset from Kaggle
     (https://www.kaggle.com/datasets/vivek468/superstore-dataset-final),
     rename the CSV to `sales_data.csv` and replace the sample file.
   - To recreate the sample file at any time: `python generate_sample_data.py`

3. Run the Python files from 01 to 06 (or run them all at once with `python run_all.py`):

   ```
   python 01_understanding.py
   python 02_cleaning.py
   python 03_eda.py
   python 04_visualization.py
   python 05_model_training.py
   python 06_test_prediction.py
   ```

4. Run the Streamlit application.

## Run Dashboard

```
python -m streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## Project Structure

```
Sales_Forecasting_Project/
├── dataset/sales_data.csv
├── output/        (cleaned data, analysis tables, 30-day forecast)
├── graphs/        (5 PNG charts)
├── models/        (sales_model.pkl)
├── 01_understanding.py ... 06_test_prediction.py
├── app.py
├── run_all.py
├── generate_sample_data.py
├── requirements.txt
└── README.md
```

## Important

This is a beginner educational forecasting model. Its accuracy depends on the dataset and
historical patterns. It does not account for holidays, promotions, stock availability or
sudden market changes, so predictions should not be treated as guaranteed business results.
