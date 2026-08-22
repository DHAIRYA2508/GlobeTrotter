from sqlalchemy.orm import Session
from typing import List, Optional
from app.repositories.expense import ExpenseRepository
from app.repositories.trip import TripRepository
from app.models.expense import Expense, ExpenseCategory
from app.schemas.expense import ExpenseCreate, ExpenseUpdate, BudgetSummaryResponse, BudgetBreakdownItem
from fastapi import HTTPException, status
import uuid

class ExpenseService:
    def __init__(self, db: Session):
        self.repo = ExpenseRepository(db)
        self.trip_repo = TripRepository(db)

    def _verify_trip_access(self, trip_id: str, user_id: str) -> None:
        trip = self.trip_repo.get_by_id(trip_id)
        if not trip:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trip not found")
        if trip.OwnerId != user_id:
            part = self.trip_repo.get_participant(trip_id, user_id)
            if not part:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    def list_expenses(self, trip_id: str, user_id: str) -> List[Expense]:
        self._verify_trip_access(trip_id, user_id)
        return self.repo.list_expenses_by_trip(trip_id)

    def list_categories(self) -> List[ExpenseCategory]:
        return self.repo.list_expense_categories()

    def create_expense(self, trip_id: str, user_id: str, schema: ExpenseCreate) -> Expense:
        self._verify_trip_access(trip_id, user_id)
        
        # Verify expense category by ID or Name
        cat = None
        if schema.ExpenseCategoryId:
            cat = self.repo.get_category_by_id(schema.ExpenseCategoryId)
            if not cat:
                cat = self.repo.get_category_by_name(schema.ExpenseCategoryId)
        
        if not cat and schema.CategoryName:
            cat = self.repo.get_category_by_name(schema.CategoryName)

        if not cat:
            cats = self.repo.list_expense_categories()
            if cats:
                cat = cats[0]
            else:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid expense category")

        paid_by = schema.PaidByUserId if schema.PaidByUserId else user_id

        new_exp = Expense(
            ExpenseId=str(uuid.uuid4()),
            TripId=trip_id,
            StopId=schema.StopId,
            ItineraryItemId=schema.ItineraryItemId,
            ExpenseCategoryId=cat.ExpenseCategoryId,
            PaidByUserId=paid_by,
            Title=schema.Title,
            Amount=schema.Amount,
            Currency=schema.Currency if schema.Currency else "USD",
            ExpenseDate=schema.ExpenseDate,
            Notes=schema.Notes
        )
        return self.repo.create_expense(new_exp)

    def update_expense(self, expense_id: str, trip_id: str, user_id: str, schema: ExpenseUpdate) -> Expense:
        self._verify_trip_access(trip_id, user_id)
        exp = self.repo.get_expense_by_id(expense_id)
        if not exp or exp.TripId != trip_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")

        for field, value in schema.model_dump(exclude_unset=True).items():
            setattr(exp, field, value)
        self.repo.commit()
        return exp

    def delete_expense(self, expense_id: str, trip_id: str, user_id: str) -> None:
        self._verify_trip_access(trip_id, user_id)
        exp = self.repo.get_expense_by_id(expense_id)
        if not exp or exp.TripId != trip_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
        self.repo.delete_expense(exp)

    def get_budget_summary(self, trip_id: str, user_id: str) -> BudgetSummaryResponse:
        self._verify_trip_access(trip_id, user_id)
        trip = self.trip_repo.get_by_id(trip_id)
        
        overall_budget = trip.Budget
        total_spent = self.repo.get_total_spent(trip_id)
        remaining = overall_budget - total_spent

        # Category breakdown
        breakdown_db = self.repo.get_category_breakdown(trip_id)
        breakdown = [BudgetBreakdownItem(CategoryName=b[0], TotalSpent=b[1]) for b in breakdown_db]

        # Daily spending
        daily_db = self.repo.get_daily_spending(trip_id)
        daily = {d[0].isoformat(): d[1] for d in daily_db}

        return BudgetSummaryResponse(
            OverallBudget=overall_budget,
            TotalSpent=total_spent,
            RemainingBudget=remaining,
            CategoryBreakdown=breakdown,
            DailySpending=daily
        )
