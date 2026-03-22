import streamlit as st
import importlib

st.set_page_config(page_title="Student AI Budget Planner", page_icon="💰", layout="wide")

def main():
    if "token" not in st.session_state:
        st.session_state.token = None
    if "page" not in st.session_state:
        st.session_state.page = "login"

    # Sidebar Navigation
    if st.session_state.token:
        st.sidebar.title("Navigation")
        if "name" in st.session_state and st.session_state.name:
            st.sidebar.markdown(f"### 👤 {st.session_state.name}")
            st.sidebar.markdown("---")
        if st.sidebar.button("Dashboard"): st.session_state.page = "dashboard"
        if st.sidebar.button("Expenses"): st.session_state.page = "expenses"
        if st.sidebar.button("Goals"): st.session_state.page = "goals"
        if st.sidebar.button("AI Advisor"): st.session_state.page = "advisor"
        if st.sidebar.button("Settings"): st.session_state.page = "settings"
        if st.sidebar.button("Logout"):
            st.session_state.token = None
            st.session_state.page = "login"
            st.rerun()

    # Route to pages (simulated multi-page via session state)
    if not st.session_state.token:
        if st.session_state.page == "register":
            from frontend.pages import register
            register.show()
        else:
            from frontend.pages import login
            login.show()
    else:
        if st.session_state.page == "dashboard":
            from frontend.pages import dashboard
            dashboard.show()
        elif st.session_state.page == "expenses":
            from frontend.pages import expenses
            expenses.show()
        elif st.session_state.page == "goals":
            from frontend.pages import goals
            goals.show()
        elif st.session_state.page == "advisor":
            from frontend.pages import ai_advisor
            ai_advisor.show()
        elif st.session_state.page == "settings":
            from frontend.pages import settings
            settings.show()

if __name__ == "__main__":
    main()
