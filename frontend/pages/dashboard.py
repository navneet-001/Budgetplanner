import streamlit as st
import pandas as pd
import plotly.express as px
from frontend.api_client import fetch_expenses, get_health_score, get_prediction

def show():
    st.title("Financial Dashboard")
    
    # Financial Health Score
    st.subheader("AI Financial Health Analysis")
    health_data = get_health_score()
    if health_data:
        score = health_data["score"]
        status = health_data["status"]
        feedback = health_data["feedback"]
        
        col1, col2 = st.columns([1, 2])
        with col1:
            st.metric("Health Score", f"{score}/100", get_delta(score))
        with col2:
            st.info(f"**Status:** {status}  \n**Feedback:** {feedback}")
    else:
        st.warning("Could not fetch health score. Please ensure backend is running.")

    # Top level metrics
    st.subheader("Overview")
    expenses = fetch_expenses()
    
    if expenses:
        df = pd.DataFrame(expenses)
        total_expenses = df['amount'].sum()
        st.metric("Total Expenses", f"₹{total_expenses:,.2f}")
        
        # Charts
        col1, col2 = st.columns(2)
        with col1:
            # Not joining with Category name here to keep it simple, but we could fetch categories
            # Let's just group by category_id for now, or display a bar chart
            st.write("Expenses over time")
            df['date_only'] = pd.to_datetime(df['date']).dt.date
            daily_exp = df.groupby('date_only')['amount'].sum().reset_index()
            fig = px.line(daily_exp, x="date_only", y="amount", title="Daily Spend")
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            st.write("Next Month Prediction")
            prediction_data = get_prediction()
            if prediction_data:
                pred_amt = prediction_data.get("prediction", 0)
                msg = prediction_data.get("message", "")
                st.metric("Predicted Expenses", f"₹{pred_amt:,.2f}")
                st.caption(msg)
            else:
                st.write("Not enough data to predict.")
    else:
        st.info("No expenses logged yet. Go to 'Expenses' to start tracking!")

def get_delta(score):
    if score >= 80: return "Excellent"
    if score >= 60: return "Good"
    if score >= 40: return "-Warning"
    return "-Critical"
