# importing the modules and files
from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.responses import JSONResponse
from schema.expense_model import Expense
from schema.expense_model_validator import Expense_Validator
from app.database import (
    load_expense_data,
    delete_data_id,
    append_expense_data,
    check_id,
    get_data_by_key
)
import re
from utils.constants import CATEGORIES
from utils.validators import date_validator

# API configurations
API_DESCRPTION = "The Expense Tracker API enables users to manage personal expenses through secure and well-structured REST endpoints. It supports full CRUD operations for expenses, with proper validation and access control."
API_VERSION = "1.0.0"

# initializing the fastapi obj
app = FastAPI(
    title="Expense Tracker API",
    version=API_VERSION,
    description=API_DESCRPTION,
)

# creating endpoints


# creating index endpoint for the API
@app.get("/")
def home():
    return {"message": "Expense Tracker API"}


# creating about endpoint for the API
@app.get("/about")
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
        "documentation": "/docs"
    }


# a post endpoint to create a new expense
@app.post("/add_expense")
def add_expense(data: Expense):

    # checking if id exists or not
    if check_id(str(data.id)):
        raise HTTPException(400, "Expense already created with same ID.")

    try:
        append_expense_data(str(data.id), data.model_dump(exclude="id"))
        return JSONResponse(
            status_code=201, content={"message": "Expense created successfully."}
        )

    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))


# a put endpoint to update an expense of given id
@app.put("/update_expense/{id}")
def update_expense(id: int, data: Expense_Validator):

    # checking if id exists or not
    if not check_id(str(id)):
        raise HTTPException(404, "Expense not found.")

    # updating the previous data with new data
    prev_data = load_expense_data()[str(id)]
    prev_data.update(data.model_dump(exclude_unset=True))

    try:
        append_expense_data(str(id), prev_data)
        return JSONResponse(
            status_code=202, content={"message": "Expense updated successfully."}
        )

    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))


# a delete endpoint to delete an expense of given id
@app.delete("/delete_expense/{id}")
def delete_expense(
    id: int = Path(
        ...,
        title="ID",
        description="Unique identifier for each expense.",
        examples=[1, 2, 3],
        gt=0
    )
):
    # checking if id exists or not
    if not check_id(str(id)):
        raise HTTPException(404, "Expense not found.")

    delete_data_id(str(id))

    return JSONResponse(
        status_code=204, content={"message": "Expense deleted successfully."}
    )


# a get endpoint to get all expenses
@app.get("/get_expenses")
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
    # valid fields for sort_by and order parameters
    sort_by_valid_fields = [None, "amount", "category"]
    order_valid_fields = ["asc", "dsc"]

    # validating sort_by and order parameters
    if sort_by not in sort_by_valid_fields:
        raise HTTPException(
            status_code=404,
            detail=f"Invalid field. Select from {sort_by_valid_fields}.",
        )

    if order not in order_valid_fields:
        raise HTTPException(
            status_code=404, detail=f"Invalid order. Select from {order_valid_fields}."
        )

    # sorting and ordering data
    data = load_expense_data()
    if sort_by is not None:
        return sorted(
            data.values(),
            key=lambda x: x.get(sort_by, 0),
            reverse=0 if order == "asc" else 1,
        )
    
    # checking if data is empty or not
    if data:
        return data
    
    raise HTTPException(status_code=404, detail="Expenses not found.")


# a get endpoint to get an expense of given id
@app.get("/get_expense/{id}")
def get_expense_by_id(
    id: int = Path(
        ...,
        title="ID",
        description="Unique identifier for each expense.",
        examples=[1, 2, 3],
        gt=0
    )
):
    # checking if id exists or not
    if not check_id(str(id)):
        raise HTTPException(404, "Expense not found.")

    return load_expense_data()[str(id)]


# a get endpoint to get all expenses of given category
@app.get("/get_expenses_by_category/{category}")
def get_expenses_by_category(
    category: str = Path(
        ...,
        title="Category",
        description="The category under the which the expense is classified, such as food, travel, or utilities.",
        examples=["Food", "Travel", "Education"],
    )
):

    # validating category
    if category not in CATEGORIES:
        raise HTTPException(
            status_code=404,
            detail=f"Invalid field. Select from {CATEGORIES}.",
        )

    # checking if data is empty or not
    data = get_data_by_key("category", category)
    if data:
        return data
    
    raise HTTPException(status_code=404, detail="Expense not found.")
    
    

# a get endpoint to get all expenses of given date
@app.get("/get_expenses_by_date/{date}")
def get_expenses_by_date(
    date: str = Path(
        ...,
        title="Date",
        description="The date on which the exepense was made.",
        examples=["2025-12-29", "2025 12 29"],
        max_length=10,
        min_length=10
    )
):
    # validating date
    try:
        date = date_validator(date)
        
    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))

    # checking if data is empty or not
    data = get_data_by_key("date", date)
    if data:
        return data
    
    raise HTTPException(status_code=404, detail="Expense not found.")



@app.get("/health")
def health_check():
    return {"status": "OK", "api-version": API_VERSION}
