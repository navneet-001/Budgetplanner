from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

response = client.post(
    "/auth/register",
    json={"email": "newuser@example.com", "name": "Test User", "password": "password123"}
)
print("Registration status:", response.status_code)
print("Registration response:", response.json())
