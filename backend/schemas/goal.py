from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class GoalBase(BaseModel):
    title: str
    target_amount: float
    deadline: Optional[datetime] = None

class GoalCreate(GoalBase):
    pass

class GoalUpdate(BaseModel):
    current_amount: Optional[float] = None

class GoalResponse(GoalBase):
    id: int
    current_amount: float
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True
