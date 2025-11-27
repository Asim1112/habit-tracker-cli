from datetime import datetime, timedelta
import os
from utils.data_loader import get_habit_data_raw, get_logs_data_raw, get_all_habits_as_dict, ensure_file_exists, LOGS_FILE, HABITS_FILE
from utils.calculations import get_streak_data

# Placeholder for console output for web compatibility.
class WebConsole:
    def print(self, *args, **kwargs):
        pass

console = WebConsole()

def log_habit_completion(selected_habit_name):
    """Allows user to log the completion of a habit.
    Returns (True, message) on success, (False, message) on failure.
    """
    ensure_file_exists(LOGS_FILE)
    habits = get_all_habits_as_dict()
    if not habits:
        return False, "No habits found. Please add a habit first."

    if selected_habit_name not in habits or habits[selected_habit_name]["status"] == "Archived":
        return False, f"Habit '{selected_habit_name}' is not active or does not exist."

    today = datetime.now().date()
    logs = get_logs_data_raw()

    # Check for duplicate logs for today
    for log_entry in logs:
        if log_entry["habit_name"] == selected_habit_name and log_entry["date"].date() == today:
            return False, f"Habit '{selected_habit_name}' already logged for today!"

    with open(LOGS_FILE, "a") as f:
        f.write(f"{selected_habit_name}|{today.strftime('%Y-%m-%d')}\n")
    return True, f"Habit '{selected_habit_name}' logged successfully for today!"

def get_log_history():
    """Returns the history of completed habits as a list of dictionaries."""
    ensure_file_exists(LOGS_FILE)
    logs = get_logs_data_raw()
    
    # Sort logs by date, newest first
    sorted_logs = sorted(logs, key=lambda x: x["date"], reverse=True)
    return sorted_logs

def get_weekly_summary_data():
    """Provides a summary of habit completion for the last 7 days.
    Returns a list of dictionaries.
    """
    ensure_file_exists(LOGS_FILE)
    habits_list = get_habit_data_raw()
    habits = {h["name"]: h for h in habits_list}
    logs = get_logs_data_raw()

    if not habits:
        return [] # No habits defined
    if not logs:
        return [] # No logs recorded

    today = datetime.now().date()
    one_week_ago = today - timedelta(days=7)

    summary_data = []

    for habit_name, habit_data in habits.items():
        if habit_data["status"] == "Active":
            completed_in_week = 0
            missed_in_week = 0
            expected_completions = 0

            # Determine expected completions based on frequency
            if habit_data["frequency"] == "Daily":
                expected_completions = 7
            elif habit_data["frequency"] == "Weekly":
                expected_completions = 1 

            for i in range(7):
                day = one_week_ago + timedelta(days=i)
                if any(log_entry["habit_name"] == habit_name and log_entry["date"].date() == day for log_entry in logs):
                    completed_in_week += 1
            
            if habit_data["frequency"] == "Daily":
                missed_in_week = expected_completions - completed_in_week
                missed_in_week = max(0, missed_in_week)

            consistency = (completed_in_week / expected_completions * 100) if expected_completions > 0 else 0
            
            current_streak, longest_streak = get_streak_data(habit_name, logs)

            summary_data.append({
                "Habit Name": habit_name,
                "Completed": completed_in_week,
                "Missed": missed_in_week,
                "Consistency": f"{consistency:.0f}%",
                "Current Streak": current_streak,
                "Longest Streak": longest_streak
            })
    
    return summary_data
