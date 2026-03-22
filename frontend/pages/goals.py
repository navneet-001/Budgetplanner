import streamlit as st
import pandas as pd
from frontend.api_client import fetch_goals, create_goal

def show():
    st.title("Financial Goals Planner")

    with st.expander("🎯 Create New Goal", expanded=False):
        title = st.text_input("Goal Name (e.g., Vacation, Laptop)")
        target_amount = st.number_input("Target Amount (₹)", min_value=1.0, step=50.0)
        deadline = st.date_input("Target Date")
        
        if st.button("Save Goal"):
            if not title or target_amount <= 0:
                st.error("Invalid goal details.")
            else:
                success = create_goal(title, target_amount, str(deadline))
                if success:
                    st.success("Goal added successfully!")
                    st.rerun()
                else:
                    st.error("Failed to add goal.")

    st.subheader("Your Savings Goals")
    goals = fetch_goals()
    if goals:
        for goal in goals:
            with st.container():
                st.write(f"### {goal['title']}")
                progress = min(1.0, goal['current_amount'] / goal['target_amount'])
                st.progress(progress)
                col1, col2 = st.columns(2)
                col1.metric("Saved", f"₹{goal['current_amount']:,.2f}")
                col2.metric("Target", f"₹{goal['target_amount']:,.2f}")
                
                # We could add an option to update the current amount here
                st.markdown("---")
    else:
        st.info("No goals set yet. Start planning!")
