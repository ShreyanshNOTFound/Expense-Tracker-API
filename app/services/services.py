# importing the modules and files
from app.schemas.expense_model import Expense
from app.schemas.expense_model_validator import Expense_Validator
from app.utils.constants import CATEGORIES
from app.utils.validators import date_validator
from app.database import load_expense_data, append_expense_data, delete_data_id


# checking if the id exists or not
def check_id(id: str) -> bool:
    return id in load_expense_data()


# filtering and returning data based on a given key
def get_data_by_key(key: str, value: str) -> dict:
    data = load_expense_data()
    current_data = {}

    for expense_id in data:
        if data[expense_id][key] == value:
            current_data[expense_id] = data[expense_id]

    return current_data


def get_expenses_service(sort_by: str, order: str) -> dict:
    # valid fields for sort_by and order parameters
    sort_by_valid_fields = [None, "amount", "category"]
    order_valid_fields = ["asc", "dsc"]

    # validating sort_by and order parameters
    if sort_by not in sort_by_valid_fields:
        raise Exception(f"Invalid field. Select from {sort_by_valid_fields}.")

    if order not in order_valid_fields:
        raise Exception(f"Invalid order. Select from {order_valid_fields}.")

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

    raise Exception("Expenses not found.")


def get_expense_by_id_service(id: int) -> dict:
    # checking if id exists or not
    if not check_id(str(id)):
        raise Exception("Expense not found.")

    return load_expense_data()[str(id)]


def get_expenses_by_category_service(category: str) -> dict:
    # validating category
    if category not in CATEGORIES:
        raise Exception(f"Invalid field. Select from {CATEGORIES}.")

    # checking if data is empty or not
    data = get_data_by_key("category", category)
    if data:
        return data

    raise Exception("Expenses not found.")


def get_expenses_by_date_service(date: str) -> dict:
    # validating date
    try:
        date = date_validator(date)

    except Exception as e:
        return Exception(500, str(e))

    # checking if data is empty or not
    data = get_data_by_key("date", date)
    if data:
        return data

    raise Exception(404, "Expenses not found.")


def update_expense_service(id: int, data: Expense_Validator) -> dict:

    # checking if id exists or not
    if not check_id(str(id)):
        raise Exception(404, "Expense not found.")

    # updating the previous data with new data
    prev_data = load_expense_data()[str(id)]
    prev_data.update(data.model_dump(exclude_unset=True))

    try:
        append_expense_data(str(id), prev_data)
        return {"message": "Expense updated successfully."}

    except Exception as e:
        return Exception(500, str(e))


def delete_expense_service(id: int) -> dict:
    # checking if id exists or not
    if not check_id(str(id)):
        raise Exception("Expense not found.")

    delete_data_id(str(id))

    return {"message": "Expense deleted successfully."}


def add_expense_service(data: Expense) -> dict:

    # checking if id exists or not
    if check_id(str(data.id)):
        raise Exception(400, "Expense already created with same ID.")

    try:
        append_expense_data(str(data.id), data.model_dump(exclude="id"))
        return {"message": "Expense created successfully."}

    except Exception as e:
        return Exception(500, str(e))
