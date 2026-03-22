import requests
import streamlit as st

BASE_URL = "http://localhost:8000"

def get_headers():
    token = st.session_state.get("token")
    if token:
        return {"Authorization": f"Bearer {token}"}
    return {}

def login(email, password):
    data = {"username": email, "password": password}
    response = requests.post(f"{BASE_URL}/auth/login", data=data)
    if response.status_code == 200:
        return response.json()
    return None

def register(email, name, password):
    data = {"email": email, "name": name, "password": password}
    response = requests.post(f"{BASE_URL}/auth/register", json=data)
    if response.status_code == 201:
        return response.json()
    return None

def fetch_profile():
    response = requests.get(f"{BASE_URL}/auth/me", headers=get_headers())
    if response.status_code == 200:
        return response.json()
    return None

def update_income(income):
    data = {"monthly_income": income}
    response = requests.put(f"{BASE_URL}/auth/me/income", json=data, headers=get_headers())
    return response.status_code == 200

def fetch_expenses():
    response = requests.get(f"{BASE_URL}/expenses/", headers=get_headers())
    return response.json() if response.status_code == 200 else []

def create_expense(title, amount, category_id, date=None):
    data = {"title": title, "amount": amount, "category_id": category_id}
    if date: data["date"] = date
    response = requests.post(f"{BASE_URL}/expenses/", json=data, headers=get_headers())
    return response.status_code == 201

def delete_expense(expense_id):
    response = requests.delete(f"{BASE_URL}/expenses/{expense_id}", headers=get_headers())
    return response.status_code == 204

def fetch_categories():
    response = requests.get(f"{BASE_URL}/expenses/categories", headers=get_headers())
    return response.json() if response.status_code == 200 else []

def get_health_score():
    response = requests.get(f"{BASE_URL}/ai/health-score", headers=get_headers())
    return response.json() if response.status_code == 200 else None

def get_prediction():
    response = requests.get(f"{BASE_URL}/ai/prediction", headers=get_headers())
    return response.json() if response.status_code == 200 else None

def chat_with_advisor(query):
    response = requests.post(f"{BASE_URL}/ai/chat", json={"query": query}, headers=get_headers())
    return response.json().get("reply") if response.status_code == 200 else "Error communicating with advisor."

def categorize_expense_ai(title):
    response = requests.post(f"{BASE_URL}/ai/categorize", json={"title": title}, headers=get_headers())
    return response.json().get("category") if response.status_code == 200 else "Other"

def fetch_goals():
    response = requests.get(f"{BASE_URL}/goals/", headers=get_headers())
    return response.json() if response.status_code == 200 else []

def create_goal(title, target_amount, deadline=None):
    data = {"title": title, "target_amount": target_amount}
    if deadline: data["deadline"] = deadline
    response = requests.post(f"{BASE_URL}/goals/", json=data, headers=get_headers())
    return response.status_code == 201
