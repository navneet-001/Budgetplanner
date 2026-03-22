import streamlit as st
from frontend.api_client import register

def show():
    st.title("Create an Account")

    with st.form("register_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Register")

        if submit:
            if not email or not password or not name:
                st.error("Please fill all fields")
            else:
                response = register(email, name, password)
                if response:
                    st.success("Registration successful! Please login.")
                    st.session_state.page = "login"
                    st.rerun()
                else:
                    st.error("Registration failed. Email might already exist.")
                    
    st.markdown("Already have an account?")
    if st.button("Login Here"):
        st.session_state.page = "login"
        st.rerun()
