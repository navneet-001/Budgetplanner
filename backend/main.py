from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database import engine, Base
from backend.config import settings
# Import models to ensure tables are created
from backend.models import User, Expense, Category, Goal, AIInsight

# Create database tables
Base.metadata.create_all(bind=engine)

from backend.routers import auth, expenses, goals, ai

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(auth.router)
app.include_router(expenses.router)
app.include_router(goals.router)
app.include_router(ai.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to AI Budget Planner API"}
