# importing the modules
import json
from app.config.config import DATABASE_PATH


# loads the JSON file and returns it in the form of dict
def load_expense_data() -> dict:
    with open(DATABASE_PATH, "r") as f:
        data = json.load(f)

    return data


# deletes the data of an expense from a given id
def delete_data_id(id: str):
    data = load_expense_data()
    del data[id]

    with open(DATABASE_PATH, "w") as f:
        json.dump(data, f)


# making insertions into the dict and dumping it into the JSON file
def append_expense_data(id: str, value: dict):
    data = load_expense_data()

    data[id] = value

    with open(DATABASE_PATH, "w") as f:
        json.dump(data, f)
