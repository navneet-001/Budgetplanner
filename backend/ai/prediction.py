import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta

def predict_next_month_expenses(expenses_list):
    if not expenses_list or len(expenses_list) < 3:
        return {"prediction": 0, "message": "Not enough data to predict. Need at least 3 expenses."}

    # Prepare data for time series regression
    df = pd.DataFrame([{"date": e.date, "amount": e.amount} for e in expenses_list])
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M')
    
    monthly_totals = df.groupby('month')['amount'].sum().reset_index()
    monthly_totals['month_index'] = range(len(monthly_totals))
    
    if len(monthly_totals) < 2:
        return {"prediction": float(monthly_totals['amount'].mean()), "message": "Based on limited data."}

    X = monthly_totals[['month_index']]
    y = monthly_totals['amount']
    
    model = LinearRegression()
    model.fit(X, y)
    
    next_month_index = len(monthly_totals)
    prediction = model.predict([[next_month_index]])[0]
    
    return {
        "prediction": max(0, float(prediction)), # non-negative
        "message": "Prediction based on linear regression of monthly totals."
    }
