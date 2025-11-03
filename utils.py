# utils.py
import json
import os
DATA_DIR = "data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)
DONORS_FILE = os.path.join(DATA_DIR, "donors.json")
RECIPIENTS_FILE = os.path.join(DATA_DIR, "recipients.json")
REQUESTS_FILE = os.path.join(DATA_DIR, "requests.json")
def init_files():
    for f in [DONORS_FILE, RECIPIENTS_FILE, REQUESTS_FILE]:
        if not os.path.exists(f):
            save_data(f, [])
def load_data(file_path):
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        return [] # Return an empty list if file is missing or empty
def save_data(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)
