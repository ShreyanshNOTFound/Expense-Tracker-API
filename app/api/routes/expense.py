# importing modules and files
from fastapi import APIRouter, Path, Body, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas.request import ExpenseIn, UpdateExpenseIn
from app.schemas.response import ExpenseOut
from uuid import UUID
from app.models.models import Expenses
from app.oauth2 import get_current_user

# initializing the router obj
router = APIRouter(prefix="/expenses", tags=["Expenses"])


# an endpoint for creating new expense
@router.post("/", response_model=ExpenseOut, status_code=201)
def add_expense(
    payload: ExpenseIn,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):

    expense = Expenses(user_id=user.user_id, **payload.model_dump(exclude_unset=True))
    db.add(expense)
    db.commit()
    db.refresh(expense)

    return expense


# an endpoint for updating expense based out of given uuid
@router.put("/{expense_uuid}", response_model=ExpenseOut, status_code=200)
def update_expense(
    expense_uuid: UUID = Path(
        ...,
        title="Expense UUID",
        description="The UUID (Universally Unique Identifier) of the expense.",
    ),
    payload: UpdateExpenseIn = Body(),
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):

    stmt = select(Expenses).where(Expenses.expense_uuid == expense_uuid)
    expense = db.execute(stmt).scalar_one_or_none()

    if not expense:
        raise HTTPException(404, "Expense Not Found.")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(expense, key, value)

    db.commit()
    db.refresh(expense)

    return expense


# an endpoint for deleting expense based out of given uuid
@router.delete("/{expense_uuid}", status_code=204)
def delete_expense(
    expense_uuid: UUID = Path(
        ...,
        title="Expense UUID",
        description="The UUID (Universally Unique Identifier) of the expense.",
    ),
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):

    stmt = select(Expenses).where(Expenses.expense_uuid == expense_uuid)
    expense = db.execute(stmt).scalar_one_or_none()

    if not expense:
        raise HTTPException(404, "Expense Not Found.")

    db.delete(expense)
    db.commit()


# an endpoint for retrieving all expenses based out of current user
@router.get("/", response_model=list[ExpenseOut], status_code=200)
def get_expenses(db: Session = Depends(get_db), user: str = Depends(get_current_user)):

    stmt = select(Expenses).where(Expenses.user_id == user.user_id)
    expenses = db.execute(stmt).scalars()

    if not expenses:
        raise HTTPException(404, "Expenses Not Found.")

    return expenses


# an endpoint for retrieving all expenses based out of given uuid
@router.get("/{expense_uuid}", response_model=ExpenseOut, status_code=200)
def get_expense_by_uuid(
    expense_uuid: UUID = Path(
        ...,
        title="Expense UUID",
        description="The UUID (Universally Unique Identifier) of the expense.",
    ),
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):
    stmt = select(Expenses).where(Expenses.expense_uuid == expense_uuid)
    expense = db.execute(stmt).scalar_one_or_none()

    if not expense:
        raise HTTPException(404, "Expense Not Found.")

    return expense
