import os
from datetime import datetime

HABITS_FILE = "database/habits.txt"
LOGS_FILE = "database/logs.txt"

def get_habit_data_raw():
    """Reads habit data from HABITS_FILE and returns a list of dictionaries."""
    try:
        with open(HABITS_FILE, "r") as f:
            habits_raw = f.readlines()
        habits = []
        for habit_line in habits_raw:
            parts = habit_line.strip().split("|")
            if len(parts) >= 6: # Ensure all parts are present
                habits.append({
                    "name": parts[0],
                    "category": parts[1],
                    "frequency": parts[2],
                    "description": parts[3],
                    "created_on": parts[4],
                    "status": parts[5],
                })
        return habits
    except FileNotFoundError:
        return []

def get_logs_data_raw():
    """Reads log data from LOGS_FILE and returns a list of dictionaries."""
    try:
        with open(LOGS_FILE, "r") as f:
            logs_raw = f.readlines()
        logs = []
        for log_line in logs_raw:
            parts = log_line.strip().split("|")
            if len(parts) >= 2: # Ensure all parts are present
                logs.append({
                    "habit_name": parts[0],
                    "date": datetime.strptime(parts[1], "%Y-%m-%d")
                })
        return logs
    except FileNotFoundError:
        return []

def get_all_habits_as_dict():
    """Reads habit data and returns a dictionary with habit names as keys."""
    habits_list = get_habit_data_raw()
    habits_dict = {}
    for habit in habits_list:
        habits_dict[habit["name"]] = habit
    return habits_dict

def ensure_file_exists(file_path):
    """Ensures that the given file exists, creating it if necessary."""
    if not os.path.exists(file_path):
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w") as f:
            pass # Create an empty file
