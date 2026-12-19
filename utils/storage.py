import json
import os

DATABASE = "data/database.json"


# read saved data or return empty lists
def load_data():
    if not os.path.exists(DATABASE):
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

    try:
        with open(DATABASE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }


# create the data folder and save the records
def save_data(data):
    os.makedirs("data", exist_ok=True)

    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)

 