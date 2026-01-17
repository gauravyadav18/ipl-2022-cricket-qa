import json
from pathlib import Path

BASE_DATA_PATH = Path("data/Indian_Premier_League_2022-03-26")

def load_json(folder: str, filename: str = None):
    folder_path = BASE_DATA_PATH / folder

    if filename:
        with open(folder_path / filename) as f:
            return json.load(f)

    # load all json files in folder
    data = []
    for file in folder_path.glob("*.json"):
        with open(file) as f:
            data.append(json.load(f))
    return data
