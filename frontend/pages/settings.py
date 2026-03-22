import streamlit as st
from frontend.api_client import fetch_profile, update_income

def show():
    st.title("Profile Settings")
    
    st.subheader("Your Information")
    profile = fetch_profile()
    
    if profile:
        st.write(f"**Name:** {profile.get('name', 'N/A')}")
        st.write(f"**Email:** {profile.get('email', 'N/A')}")
        
        current_income = profile.get("monthly_income", 0.0)
        
        st.markdown("---")
        st.subheader("Financial Details")
        
        with st.form("income_form"):
            new_income = st.number_input("Monthly Income (₹)", min_value=0.0, step=1000.0, value=float(current_income))
            submit = st.form_submit_button("Save Income")
            
            if submit:
                success = update_income(new_income)
                if success:
                    st.success("Income updated successfully!")
                    st.rerun()
                else:
                    st.error("Failed to update income.")
    else:
        st.error("Could not load profile information.")
