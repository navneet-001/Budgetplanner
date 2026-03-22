from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from backend.database import get_db
from backend.models.expense import Expense
from backend.models.goal import Goal
from backend.models.user import User
from backend.security import get_current_user
from backend.ai.prediction import predict_next_month_expenses
from backend.ai.categorization import categorize_expense
from backend.ai.health_score import calculate_health_score
from backend.ai.advisor import get_advisor_response
from pydantic import BaseModel

router = APIRouter(prefix="/ai", tags=["AI Integration"])

class ChatRequest(BaseModel):
    query: str

class CategorizeRequest(BaseModel):
    title: str

@router.get("/health-score")
def get_health_score(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Calculate monthly income and expenses
    current_month_expenses = db.query(Expense).filter(
        Expense.owner_id == current_user.id
        # In a real app we'd filter by current month here
    ).all()
    
    total_expenses = sum(e.amount for e in current_month_expenses)
    goals = db.query(Goal).filter(Goal.owner_id == current_user.id).all()
    
    score_data = calculate_health_score(current_user.monthly_income, total_expenses, goals)
    return score_data

@router.get("/prediction")
def get_prediction(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Get all past expenses for this user to pass to the model
    expenses = db.query(Expense).filter(Expense.owner_id == current_user.id).order_by(Expense.date).all()
    prediction_data = predict_next_month_expenses(expenses)
    return prediction_data

@router.post("/chat")
def chat_with_advisor(request: ChatRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    current_month_expenses = db.query(Expense).filter(Expense.owner_id == current_user.id).all()
    total_expenses = sum(e.amount for e in current_month_expenses)
    goals = db.query(Goal).filter(Goal.owner_id == current_user.id).all()
    
    score_data = calculate_health_score(current_user.monthly_income, total_expenses, goals)
    
    context = {"health_score": score_data["score"]}
    response = get_advisor_response(request.query, context)
    return {"reply": response}

@router.post("/categorize")
def categorize(request: CategorizeRequest):
    cat = categorize_expense(request.title)
    return {"category": cat}
