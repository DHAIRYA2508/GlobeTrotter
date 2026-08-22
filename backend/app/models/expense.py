from sqlalchemy import Column, String, Text, DateTime, Date, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from app.core.database import Base

def generate_uuid():
    return str(uuid.uuid4())

class ExpenseCategory(Base):
    __tablename__ = "expense_categories"

    ExpenseCategoryId = Column(String(38), primary_key=True, default=generate_uuid)
    CategoryName = Column(String(50), unique=True, nullable=False)
    Description = Column(String(255), nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

class Expense(Base):
    __tablename__ = "expenses"

    ExpenseId = Column(String(38), primary_key=True, default=generate_uuid)
    TripId = Column(String(38), ForeignKey("trips.TripId", ondelete="CASCADE"), nullable=False)
    StopId = Column(String(38), ForeignKey("trip_stops.StopId", ondelete="SET NULL"), nullable=True)
    ItineraryItemId = Column(String(38), ForeignKey("itinerary_items.ItemId", ondelete="SET NULL"), nullable=True)
    ExpenseCategoryId = Column(String(38), ForeignKey("expense_categories.ExpenseCategoryId", ondelete="RESTRICT"), nullable=False)
    PaidByUserId = Column(String(38), ForeignKey("users.UserId", ondelete="RESTRICT"), nullable=False)
    Title = Column(String(150), nullable=False)
    Amount = Column(Numeric(10, 2), default=0.00, nullable=False)
    Currency = Column(String(3), default="USD", nullable=False)
    ExpenseDate = Column(Date, nullable=False)
    ReceiptImagePath = Column(String(255), nullable=True)
    Notes = Column(Text, nullable=True)
    CreatedOn = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    trip = relationship("Trip", back_populates="expenses")
    stop = relationship("TripStop", back_populates="expenses")
    itinerary_item = relationship("ItineraryItem", back_populates="expenses")
    category = relationship("ExpenseCategory")
    payer = relationship("User")
