# importing files and modules
import uuid
from datetime import datetime, date
from decimal import Decimal
from typing import Optional, List
from sqlalchemy import (
    BIGINT,
    NUMERIC,
    TIMESTAMP,
    TEXT,
    CheckConstraint,
    ForeignKey,
    Identity,
    text,
    DATE,
)
from sqlalchemy.dialects.postgresql import UUID, ENUM
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.enums import *
from app.db import Base


# a table to store all user's credentials
class Users(Base):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(
        BIGINT, Identity(always=True), primary_key=True
    )
    user_uuid: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        nullable=False,
        server_default=text("gen_random_uuid()"),
        unique=True,
    )
    email: Mapped[str] = mapped_column(TEXT, nullable=False, unique=True)
    password: Mapped[str] = mapped_column(TEXT, nullable=False)
    full_name: Mapped[Optional[str]] = mapped_column(TEXT)
    dob: Mapped[Optional[date]] = mapped_column(DATE)
    profession: Mapped[Optional[ProfessionType]] = mapped_column(
        ENUM(ProfessionType, name="profession_type", create_type=True)
    )
    subscription_status: Mapped[SubscriptionStatusType] = mapped_column(
        ENUM(
            SubscriptionStatusType, name="subscription_status_type", create_type=True
        ),
        nullable=False,
    )
    subscription_start_date: Mapped[date] = mapped_column(DATE, nullable=False)
    subscription_end_date: Mapped[date] = mapped_column(DATE, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), nullable=False, server_default=text("now()")
    )
    city: Mapped[Optional[str]] = mapped_column(TEXT)
    state: Mapped[Optional[str]] = mapped_column(TEXT)
    country: Mapped[Optional[str]] = mapped_column(TEXT, server_default="India")
    income_range: Mapped[Optional[IncomeRangeType]] = mapped_column(
        ENUM(IncomeRangeType, name="income_range_type", create_type=True)
    )
    expenses: Mapped[List["Expenses"]] = relationship(
        "Expenses",
        back_populates="user",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    __table_args__ = (
        CheckConstraint("dob IS NULL OR dob <= CURRENT_DATE", name="check_dob"),
        CheckConstraint(
            "subscription_start_date <= subscription_end_date",
            name="check_subscription_date",
        ),
    )


# a table to store all user's expenses
class Expenses(Base):
    __tablename__ = "expenses"
    expense_id: Mapped[int] = mapped_column(
        BIGINT, Identity(always=True), primary_key=True
    )
    user_id: Mapped[int] = mapped_column(
        BIGINT, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False
    )
    expense_uuid: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        nullable=False,
        server_default=text("gen_random_uuid()"),
        unique=True,
    )
    amount: Mapped[Decimal] = mapped_column(NUMERIC(10, 2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), nullable=False, server_default=text("now()")
    )
    description: Mapped[Optional[str]] = mapped_column(TEXT)
    category: Mapped[CategoryType] = mapped_column(
        ENUM(CategoryType, name="category_type", create_type=True), nullable=False
    )
    merchant_name: Mapped[Optional[str]] = mapped_column(TEXT)
    transaction_type: Mapped[TransactionType] = mapped_column(
        ENUM(TransactionType, name="transaction_type_enum", create_type=True),
        nullable=False,
    )
    payment_method: Mapped[PaymentMethod] = mapped_column(
        ENUM(PaymentMethod, name="payment_method_type", create_type=True),
        nullable=False,
    )
    user: Mapped["Users"] = relationship("Users", back_populates="expenses")
    __table_args__ = (
        CheckConstraint(
            "amount > 0 AND amount <= 1000000", name="ck_expense_amount_range"
        ),
    )
