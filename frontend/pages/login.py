import streamlit as st
from frontend.api_client import login

def show():
    st.title("Login to AI Budget Planner")

    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

        if submit:
            response = login(email, password)
            if response and "access_token" in response:
                st.session_state.token = response["access_token"]
                st.session_state.name = response.get("name", "User")
                st.session_state.page = "dashboard"
                st.rerun()
            else:
                st.error("Invalid email or password.")
                
    st.markdown("Don't have an account?")
    if st.button("Register Here"):
        st.session_state.page = "register"
        st.rerun()
