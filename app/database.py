# importing the modules
import json


# creating CRUD functions

DATABASE_PATH = "data/database.json"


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
def append_expense_data(key: str, value: dict):
    data = load_expense_data()

    data[key] = value

    with open(DATABASE_PATH, "w") as f:
        json.dump(data, f)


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
