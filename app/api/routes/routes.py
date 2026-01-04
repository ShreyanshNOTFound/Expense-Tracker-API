# importing the modules and files
from fastapi import APIRouter, HTTPException, Path, Query
from fastapi.responses import JSONResponse
from app.schemas.expense_model import Expense
from app.schemas.expense_model_validator import Expense_Validator
from app.services.services import (
    get_expenses_service,
    get_expense_by_id_service,
    get_expenses_by_category_service,
    get_expenses_by_date_service,
    update_expense_service,
    delete_expense_service,
    add_expense_service,
)
from app.utils.constants import API_DESCRPTION, API_VERSION

router = APIRouter()


# creating index endpoint for the API
@router.get("/")
def home():
    return {"message": "Expense Tracker API"}


# creating about endpoint for the API
@router.get("/about")
def about():
    return {
        "message": API_DESCRPTION,
        "endpoints": {
            "Add Expense": "/add_expense",
            "Update Expense": "/update_expense",
            "Delete Expense": "/delete_expense",
            "Get Expenses": "/get_expenses?sort_by=None&order=asc",
            "Get Expense By ID": "/get_expense/{id}",
            "Get Expenses By Category": "/get_expenses_by_categpry/{category}",
            "Get Expenses By Date": "/get_expenses_by_date/{date}",
        },
        "documentation": "/docs",
    }


# a post endpoint to create a new expense
@router.post("/add_expense")
def add_expense(data: Expense):
    try:
        return JSONResponse(status_code=201, content=add_expense_service(data))
    except Exception as e:
        status_code, detail = e.args
        if status_code == 500:
            return JSONResponse(content=detail, status_code=status_code)
        raise HTTPException(status_code=status_code, detail=detail)


# a put endpoint to update an expense of given id
@router.put("/update_expense/{id}")
def update_expense(id: int, data: Expense_Validator):
    try:
        return JSONResponse(content=update_expense_service(id, data), status_code=202)
    except Exception as e:
        status_code, detail = e.args
        if status_code == 500:
            return JSONResponse(content=detail, status_code=status_code)
        raise HTTPException(status_code=status_code, detail=detail)


# a delete endpoint to delete an expense of given id
@router.delete("/delete_expense/{id}")
def delete_expense(
    id: int = Path(
        ...,
        title="ID",
        description="Unique identifier for each expense.",
        examples=[1, 2, 3],
        gt=0,
    )
):

    try:
        return JSONResponse(status_code=200, content=delete_expense_service(id))
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


# a get endpoint to get all expenses
@router.get("/get_expenses")
def get_expenses(
    sort_by: str = Query(
        None,
        title="Sort By",
        description="Sort on the basis of amount or category",
        examples=[None, "amount", "category"],
    ),
    order: str = Query(
        "asc",
        title="Order",
        description="Sort in either asc or dsc order.",
        examples=["asc", "dsc"],
    ),
):
    try:
        return get_expenses_service(sort_by, order)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


# a get endpoint to get an expense of given id
@router.get("/get_expense/{id}")
def get_expense_by_id(
    id: int = Path(
        ...,
        title="ID",
        description="Unique identifier for each expense.",
        examples=[1, 2, 3],
        gt=0,
    )
):
    try:
        return get_expense_by_id_service(id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


# a get endpoint to get all expenses of given category
@router.get("/get_expenses_by_category/{category}")
def get_expenses_by_category(
    category: str = Path(
        ...,
        title="Category",
        description="The category under the which the expense is classified, such as food, travel, or utilities.",
        examples=["Food", "Travel", "Education"],
    )
):

    try:
        return get_expenses_by_category_service(category)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


# a get endpoint to get all expenses of given date
@router.get("/get_expenses_by_date/{date}")
def get_expenses_by_date(
    date: str = Path(
        ...,
        title="Date",
        description="The date on which the exepense was made.",
        examples=["2025-12-29", "2025 12 29"],
        max_length=10,
        min_length=10,
    )
):
    try:
        return get_expenses_by_date_service(date)
    except Exception as e:
        status_code, detail = e.args
        if status_code == 500:
            return JSONResponse(content=detail, status_code=status_code)
        raise HTTPException(status_code=status_code, detail=detail)


@router.get("/health")
def health_check():

    return {"status": "OK", "api-version": API_VERSION}
