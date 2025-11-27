import os
import csv
import json
from datetime import datetime
import zipfile
import glob
from utils.data_loader import get_habit_data_raw, get_logs_data_raw, HABITS_FILE, LOGS_FILE

# Placeholder for console output for web compatibility.
class WebConsole:
    def print(self, *args, **kwargs):
        pass

console = WebConsole()

BACKUP_DIR = "database/backups"
os.makedirs(BACKUP_DIR, exist_ok=True)



def export_habits_csv_data():
    """Exports habit data to a CSV string.
    Returns (csv_string, filename) on success, (None, message) on failure.
    """
    habits = get_habit_data_raw() # Using raw data
    if not habits:
        return None, "No habits to export."

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    file_name = f"habits_export_{timestamp}.csv"
    
    try:
        import io
        output = io.StringIO()
        fieldnames = ["name", "category", "frequency", "description", "created_on", "status"]
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(habits)
        return output.getvalue(), file_name
    except Exception as e:
        return None, f"Error exporting habits to CSV: {e}"


def export_habits_json_data():
    """Exports habit data to a JSON string.
    Returns (json_string, filename) on success, (None, message) on failure.
    """
    habits = get_habit_data_raw()
    if not habits:
        return None, "No habits to export."

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    file_name = f"habits_export_{timestamp}.json"

    try:
        json_string = json.dumps(habits, indent=4)
        return json_string, file_name
    except Exception as e:
        return None, f"Error exporting habits to JSON: {e}"

def get_monthly_report_export_data():
    """Returns a message for the monthly report export (placeholder)."""
    return {"message": "Monthly Report export feature is under development."}

def import_habits_data(file_content, file_type):
    """Imports habits from file content (CSV or JSON string).
    Returns (True, message) on success, (False, message) on failure.
    """
    if not file_content:
        return False, "File content is empty."

    imported_habits = []
    if file_type == "csv":
        try:
            import io
            csvfile = io.StringIO(file_content)
            reader = csv.DictReader(csvfile)
            imported_habits = list(reader)
        except Exception as e:
            return False, f"Error reading CSV content: {e}"
    elif file_type == "json":
        try:
            imported_habits = json.loads(file_content)
        except Exception as e:
            return False, f"Error reading JSON content: {e}"
    else:
        return False, "Unsupported file type. Only .csv and .json are supported."

    if not imported_habits:
        return False, "No habits found in the provided content to import."

    existing_habits = get_habit_data_raw()
    existing_habit_names = {h["name"] for h in existing_habits}
    
    new_habits_count = 0
    # For simplicity, we are not updating existing habits, just adding new ones.
    # A more robust import would handle merging/updating and report updated_habits_count.
    
    with open(HABITS_FILE, "a") as f:
        for habit in imported_habits:
            if "name" in habit and habit["name"] not in existing_habit_names:
                f.write(f"{habit.get('name', 'N/A')}|{habit.get('category', 'N/A')}|{habit.get('frequency', 'Daily')}|{habit.get('description', '')}|{habit.get('created_on', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))}|{habit.get('status', 'Active')}\n")
                new_habits_count += 1
                
    return True, f"Import complete: Added {new_habits_count} new habits."

def create_backup_data():
    """Creates a timestamped zip backup of database files and returns its content.
    Returns (backup_bytes, filename) on success, (None, message) on failure.
    """
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"habit_tracker_backup_{timestamp}.zip"
    
    try:
        import io
        backup_buffer = io.BytesIO()
        with zipfile.ZipFile(backup_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
            if os.path.exists(HABITS_FILE):
                zipf.write(HABITS_FILE, os.path.basename(HABITS_FILE))
            if os.path.exists(LOGS_FILE):
                zipf.write(LOGS_FILE, os.path.basename(LOGS_FILE))
        backup_buffer.seek(0)
        
        # Also save to disk for local backup management (like clean_old_backups)
        local_backup_path = os.path.join(BACKUP_DIR, filename)
        with open(local_backup_path, "wb") as f:
            f.write(backup_buffer.getvalue())

        clean_old_backups() # Clean old backups on disk
        return backup_buffer.getvalue(), filename
    except Exception as e:
        return None, f"Error creating backup: {e}"

def clean_old_backups():
    """Keeps only the latest 10 backup files."""
    backup_files = sorted(glob.glob(os.path.join(BACKUP_DIR, "*.zip")), key=os.path.getmtime, reverse=True)
    for old_backup in backup_files[10:]:
        os.remove(old_backup)
        console.print(f"[bold blue]Removed old backup: {old_backup}[/bold blue]")

def get_data_validation_results():
    """Performs basic data validation on habit and log files and returns results.
    Returns a dictionary with status and a list of messages.
    """
    validation_messages = []
    status = "success"

    # Validate habits.txt
    habits = get_habit_data_raw()
    if not habits:
        validation_messages.append("Error: Habits file is empty or missing.")
        status = "warning" # or "error" if critical
    else:
        for i, habit in enumerate(habits):
            required_keys = ["name", "category", "frequency", "created_on", "status"]
            if not all(key in habit for key in required_keys):
                validation_messages.append(f"Warning: Malformed habit entry at line {i+1} in habits.txt: Missing one or more of {required_keys}. Entry: {habit}")
                status = "warning"
            # Add more specific validation if needed, e.g., date format for created_on

    # Validate logs.txt
    logs = get_logs_data_raw()
    if not logs:
        validation_messages.append("Error: Logs file is empty or missing.")
        status = "warning"
    else:
        for i, log in enumerate(logs):
            required_keys = ["habit_name", "date"]
            if not all(key in log for key in required_keys):
                validation_messages.append(f"Warning: Malformed log entry at line {i+1} in logs.txt: Missing one or more of {required_keys}. Entry: {log}")
                status = "warning"
            else:
                try:
                    datetime.strptime(log["date"], "%Y-%m-%d")
                except ValueError:
                    validation_messages.append(f"Warning: Invalid date format for log entry at line {i+1} in logs.txt: {log['date']}")
                    status = "warning"
    
    if not validation_messages:
        validation_messages.append("Data validation complete. No issues found.")

    return {"status": status, "messages": validation_messages}
