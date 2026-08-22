from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional, Tuple, Dict
from decimal import Decimal
from datetime import date
from app.models.expense import Expense, ExpenseCategory

class ExpenseRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_expense_by_id(self, expense_id: str) -> Optional[Expense]:
        return self.db.query(Expense).filter(Expense.ExpenseId == expense_id).first()

    def list_expenses_by_trip(self, trip_id: str) -> List[Expense]:
        return self.db.query(Expense).filter(Expense.TripId == trip_id).order_by(Expense.ExpenseDate.desc()).all()

    def list_expense_categories(self) -> List[ExpenseCategory]:
        return self.db.query(ExpenseCategory).order_by(ExpenseCategory.CategoryName).all()

    def get_category_by_id(self, cat_id: str) -> Optional[ExpenseCategory]:
        return self.db.query(ExpenseCategory).filter(ExpenseCategory.ExpenseCategoryId == cat_id).first()

    def get_category_by_name(self, name: str) -> Optional[ExpenseCategory]:
        return self.db.query(ExpenseCategory).filter(func.lower(ExpenseCategory.CategoryName) == func.lower(name)).first()

    def create_expense(self, exp: Expense) -> Expense:
        self.db.add(exp)
        self.db.commit()
        self.db.refresh(exp)
        return exp

    def delete_expense(self, exp: Expense) -> None:
        self.db.delete(exp)
        self.db.commit()

    def commit(self) -> None:
        self.db.commit()

    # Aggregations
    def get_total_spent(self, trip_id: str) -> Decimal:
        val = self.db.query(func.sum(Expense.Amount)).filter(Expense.TripId == trip_id).scalar()
        return Decimal(val) if val is not None else Decimal("0.00")

    def get_category_breakdown(self, trip_id: str) -> List[Tuple[str, Decimal]]:
        results = self.db.query(
            ExpenseCategory.CategoryName,
            func.sum(Expense.Amount)
        ).join(
            Expense, Expense.ExpenseCategoryId == ExpenseCategory.ExpenseCategoryId
        ).filter(
            Expense.TripId == trip_id
        ).group_by(
            ExpenseCategory.CategoryName
        ).all()
        return [(r[0], Decimal(r[1]) if r[1] is not None else Decimal("0.00")) for r in results]

    def get_daily_spending(self, trip_id: str) -> List[Tuple[date, Decimal]]:
        results = self.db.query(
            Expense.ExpenseDate,
            func.sum(Expense.Amount)
        ).filter(
            Expense.TripId == trip_id
        ).group_by(
            Expense.ExpenseDate
        ).order_by(
            Expense.ExpenseDate
        ).all()
        return [(r[0], Decimal(r[1]) if r[1] is not None else Decimal("0.00")) for r in results]
