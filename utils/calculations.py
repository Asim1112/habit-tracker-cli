from datetime import datetime, timedelta

def calculate_completion_rate(habit_name, habits, logs):
    """Calculates the completion rate of a habit."""
    habit = habits.get(habit_name)
    if not habit:
        return 0

    created_date = datetime.strptime(habit["created_on"], "%Y-%m-%d %H:%M:%S")
    days_since_creation = (datetime.now() - created_date).days
    
    if habit["frequency"] == "Daily":
        expected_completions = days_since_creation + 1
    elif habit["frequency"] == "Weekly":
        expected_completions = (days_since_creation // 7) + 1
    else:
        expected_completions = 0 # Or handle other frequencies

    if expected_completions == 0:
        return 0

    actual_completions = len([log for log in logs if log["habit_name"] == habit_name])
    return (actual_completions / expected_completions) * 100

def get_streak_data(habit_name, logs):
    """Calculates current and longest streak for a given habit."""
    habit_logs = sorted([log["date"] for log in logs if log["habit_name"] == habit_name])
    if not habit_logs:
        return 0, 0

    current_streak = 0
    longest_streak = 0
    temp_streak = 0
    today = datetime.now().date()
    yesterday = today - timedelta(days=1)

    # Check if habit was completed today or yesterday for current streak calculation
    if habit_logs and habit_logs[-1].date() == today:
        current_streak = 1
        temp_streak = 1
    elif habit_logs and habit_logs[-1].date() == yesterday:
        current_streak = 1
        temp_streak = 1
    
    # Iterate backwards from the second to last log entry
    for i in range(len(habit_logs) - 2, -1, -1):
        diff = (habit_logs[i+1].date() - habit_logs[i].date()).days
        if diff == 1:
            temp_streak += 1
        elif diff > 1:
            longest_streak = max(longest_streak, temp_streak)
            temp_streak = 0 # Reset temp_streak if there's a gap
        else: # diff == 0, duplicate entry, do nothing
            pass

        # Update current streak if we are processing recent logs
        if habit_logs[i+1].date() == today or habit_logs[i+1].date() == yesterday:
            current_streak = temp_streak
    
    longest_streak = max(longest_streak, temp_streak) # Final check for longest streak

    return current_streak, longest_streak