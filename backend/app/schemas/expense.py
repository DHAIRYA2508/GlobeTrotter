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

from pydantic import BaseModel, Field, AliasChoices, ConfigDict

class ExpenseCreate(BaseModel):
    ExpenseCategoryId: Optional[str] = Field(None, validation_alias=AliasChoices('ExpenseCategoryId', 'category_id', 'Category', 'category'))
    CategoryName: Optional[str] = Field(None, validation_alias=AliasChoices('CategoryName', 'Category', 'category'))
    PaidByUserId: Optional[str] = Field(None, validation_alias=AliasChoices('PaidByUserId', 'paid_by_user_id'))
    Title: str = Field(..., max_length=150)
    Amount: Decimal
    Currency: str = "USD"
    ExpenseDate: date = Field(..., validation_alias=AliasChoices('ExpenseDate', 'date', 'expense_date'))
    StopId: Optional[str] = None
    ItineraryItemId: Optional[str] = None
    Notes: Optional[str] = None

    model_config = ConfigDict(populate_by_name=True)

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
