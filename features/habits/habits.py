from datetime import datetime
import os
from utils.data_loader import get_habit_data_raw, ensure_file_exists, HABITS_FILE

# Placeholder for console output for web compatibility.
# In a CLI context, this would print to console.
# For Streamlit, outputs will be handled by st. functions in web/app.py.
class WebConsole:
    def print(self, *args, **kwargs):
        pass

console = WebConsole()

def add_habit(name, category, frequency, description):
    """Adds a new habit to the habits file.
    Returns (True, message) on success, (False, message) on failure.
    """
    ensure_file_exists(HABITS_FILE)
    habits = get_habit_data_raw()
    if any(h['name'].lower() == name.lower() for h in habits):
        return False, f"Habit '{name}' already exists. Please choose a different name."
    
    created_on = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "Active"

    with open(HABITS_FILE, "a") as f:
        f.write(f"{name}|{category}|{frequency}|{description}|{created_on}|{status}\n")
    return True, f"Habit '{name}' added successfully!"

def get_all_habits():
    """Returns all habits as a list of dictionaries."""
    return get_habit_data_raw()

def archive_habit(habit_to_archive):
    """Archives a habit.
    Returns (True, message) on success, (False, message) on failure.
    """
    habits = get_habit_data_raw()
    if not habits:
        return False, "No habits found to archive."

    found = False
    updated_habits_content = []
    with open(HABITS_FILE, "w") as f: # Open in write mode to rewrite the file
        for habit in habits:
            if habit["name"] == habit_to_archive:
                if habit["status"] == "Archived":
                    # Already archived, consider it a success or a different message
                    found = True 
                    updated_habits_content.append(f"{habit['name']}|{habit['category']}|{habit['frequency']}|{habit['description']}|{habit['created_on']}|{habit['status']}\n")
                else:
                    habit["status"] = "Archived"
                    found = True
                    updated_habits_content.append(f"{habit['name']}|{habit['category']}|{habit['frequency']}|{habit['description']}|{habit['created_on']}|{habit['status']}\n")
            else:
                updated_habits_content.append(f"{habit['name']}|{habit['category']}|{habit['frequency']}|{habit['description']}|{habit['created_on']}|{habit['status']}\n")
        f.writelines(updated_habits_content)

    if found:
        return True, f"Habit '{habit_to_archive}' archived successfully!"
    else:
        return False, f"Habit '{habit_to_archive}' not found or could not be archived."

def search_habit(keyword):
    """Searches for a habit by keyword.
    Returns a list of matching habit dictionaries.
    """
    if not keyword:
        return []

    habits = get_habit_data_raw()
    if not habits:
        return []

    found_habits = []
    for habit in habits:
        if keyword.lower() in habit["name"].lower() or \
           keyword.lower() in habit["description"].lower() or \
           keyword.lower() in habit["category"].lower():
            found_habits.append(habit)
    return found_habits