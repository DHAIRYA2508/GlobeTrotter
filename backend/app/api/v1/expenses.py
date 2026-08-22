from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.expense import ExpenseCreate, ExpenseUpdate, ExpenseResponse, ExpenseCategoryResponse, BudgetSummaryResponse
from app.services.expense import ExpenseService
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/categories", response_model=List[ExpenseCategoryResponse])
def list_categories(db: Session = Depends(get_db)):
    service = ExpenseService(db)
    return service.list_categories()

@router.post("/trips/{trip_id}", response_model=ExpenseResponse, status_code=status.HTTP_201_CREATED)
def create_expense(trip_id: str, schema: ExpenseCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ExpenseService(db)
    return service.create_expense(trip_id, current_user.UserId, schema)

@router.get("/trips/{trip_id}", response_model=List[ExpenseResponse])
def list_expenses(trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ExpenseService(db)
    return service.list_expenses(trip_id, current_user.UserId)

@router.put("/{expense_id}/trips/{trip_id}", response_model=ExpenseResponse)
def update_expense(expense_id: str, trip_id: str, schema: ExpenseUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ExpenseService(db)
    return service.update_expense(expense_id, trip_id, current_user.UserId, schema)

@router.delete("/{expense_id}/trips/{trip_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: str, trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ExpenseService(db)
    service.delete_expense(expense_id, trip_id, current_user.UserId)

@router.get("/trips/{trip_id}/budget", response_model=BudgetSummaryResponse)
def get_budget_summary(trip_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    service = ExpenseService(db)
    return service.get_budget_summary(trip_id, current_user.UserId)
