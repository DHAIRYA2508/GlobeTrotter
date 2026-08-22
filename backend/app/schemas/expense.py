from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from decimal import Decimal
from datetime import datetime, date

class ExpenseCategoryResponse(BaseModel):
    ExpenseCategoryId: str
    CategoryName: str
    Description: Optional[str] = None
    CreatedOn: datetime

    class Config:
        from_attributes = True

class ExpenseCreate(BaseModel):
    ExpenseCategoryId: str
    PaidByUserId: str
    Title: str = Field(..., max_length=150)
    Amount: Decimal
    Currency: str = "USD"
    ExpenseDate: date
    StopId: Optional[str] = None
    ItineraryItemId: Optional[str] = None
    Notes: Optional[str] = None

class ExpenseUpdate(BaseModel):
    ExpenseCategoryId: Optional[str] = None
    PaidByUserId: Optional[str] = None
    Title: Optional[str] = None
    Amount: Optional[Decimal] = None
    Currency: Optional[str] = None
    ExpenseDate: Optional[date] = None
    StopId: Optional[str] = None
    ItineraryItemId: Optional[str] = None
    Notes: Optional[str] = None

class ExpenseResponse(BaseModel):
    ExpenseId: str
    TripId: str
    StopId: Optional[str] = None
    ItineraryItemId: Optional[str] = None
    ExpenseCategoryId: str
    PaidByUserId: str
    Title: str
    Amount: Decimal
    Currency: str
    ExpenseDate: date
    ReceiptImagePath: Optional[str] = None
    Notes: Optional[str] = None
    CreatedOn: datetime
    category: Optional[ExpenseCategoryResponse] = None

    class Config:
        from_attributes = True

class BudgetBreakdownItem(BaseModel):
    CategoryName: str
    TotalSpent: Decimal

class BudgetSummaryResponse(BaseModel):
    OverallBudget: Decimal
    TotalSpent: Decimal
    RemainingBudget: Decimal
    CategoryBreakdown: List[BudgetBreakdownItem] = []
    DailySpending: Dict[str, Decimal] = {}
