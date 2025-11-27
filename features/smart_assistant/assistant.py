from datetime import datetime, timedelta
import os
import random
from utils.data_loader import get_habit_data_raw, get_logs_data_raw, get_all_habits_as_dict
from utils.calculations import get_streak_data

# Placeholder for console output for web compatibility.
class WebConsole:
    def print(self, *args, **kwargs):
        pass

console = WebConsole()

def get_daily_habit_check_data():
    """Returns data for a daily check of habits."""
    habits = get_all_habits_as_dict()
    logs = get_logs_data_raw()
    today = datetime.now().date()

    if not habits:
        return {"message": "No habits defined.", "completed": [], "missed": [], "streak_warnings": [], "tip": ""}

    completed_today = [log["habit_name"] for log in logs if log["date"].date() == today]
    active_habits = [name for name, data in habits.items() if data["status"] == "Active"]
    missed_habits = [name for name in active_habits if name not in completed_today]
    
    # Streak warnings for habits not completed today
    streak_warnings = []
    for habit_name in missed_habits:
        current_streak, _ = get_streak_data(habit_name, logs) # get_streak_data returns (current, longest)
        if current_streak > 2: # Give warning for streaks of 3 or more
            streak_warnings.append(f"'{habit_name}' (Current streak: {current_streak} days)")

    tips = [
        "Stay hydrated! Drink a glass of water right now.",
        "Take a 5-minute break to stretch and clear your mind.",
        "Plan your top 3 priorities for tomorrow.",
        "Reflect on one thing you're grateful for today."
    ]
    quick_tip = random.choice(tips)
    
    return {
        "message": "Daily habit check data retrieved.",
        "completed": completed_today,
        "missed": missed_habits,
        "streak_warnings": streak_warnings,
        "tip": quick_tip
    }


def get_smart_recommendations_data():
    """Provides smart recommendations based on habit patterns."""
    habits = get_all_habits_as_dict()
    logs = get_logs_data_raw()
    if not habits or not logs:
        return {"message": "Not enough data for smart recommendations yet.", "recommendations": []}
        
    recommendations = []
    
    # Recommendation for consistently missed habits
    for habit_name, data in habits.items():
        if data["status"] == "Active" and data["frequency"] == "Daily":
            # Check for habits missed for 3 consecutive days
            missed_streak = 0
            for i in range(1, 4):
                day_to_check = datetime.now().date() - timedelta(days=i)
                if not any(log["habit_name"] == habit_name and log["date"].date() == day_to_check for log in logs):
                    missed_streak += 1
            if missed_streak >= 3:
                recommendations.append(f"You seem to be struggling with '{habit_name}'. Try breaking it into a smaller step.")

    # Recommendation for strong streaks
    for habit_name, data in habits.items():
        if data["status"] == "Active":
            current_streak, _ = get_streak_data(habit_name, logs)
            if current_streak > 10: # Strong streak
                recommendations.append(f"Your streak for '{habit_name}' is amazing! Consider setting a new, related goal.")

    if recommendations:
        return {"message": "Smart recommendations generated.", "recommendations": recommendations}
    else:
        return {"message": "No specific recommendations at the moment. Keep up the good work!", "recommendations": []}

def get_alerts_data():
    """Generates alerts for habit performance."""
    habits = get_all_habits_as_dict()
    logs = get_logs_data_raw()
    if not habits:
        return {"message": "No habits defined to generate alerts.", "alerts": []}

    alerts = []

    # Streak break alerts
    yesterday = datetime.now().date() - timedelta(days=1)
    for habit_name, data in habits.items():
        if data["status"] == "Active":
            logged_today = any(log["habit_name"] == habit_name and log["date"].date() == datetime.now().date() for log in logs)
            logged_yesterday = any(log["habit_name"] == habit_name and log["date"].date() == yesterday for log in logs)
            
            if logged_yesterday and not logged_today:
                alerts.append(f"[Potential Streak Break] Habit '{habit_name}' was completed yesterday but not yet today.")
    
    # Inactive habits reminder
    for habit_name, data in habits.items():
        if data["status"] == "Archived":
            alerts.append(f"[Reminder] '{habit_name}' is archived. Consider reactivating or replacing it.")
    
    if alerts:
        return {"message": "System alerts generated.", "alerts": alerts}
    else:
        return {"message": "No critical alerts at this time.", "alerts": []}


def get_improvement_suggestions_data():
    """Provides general suggestions for life improvement."""
    suggestions = {
        "Productivity": [
            "Use the Pomodoro Technique: 25 minutes of focused work, then a 5-minute break.",
            "Try the 2-minute rule: If a task takes less than two minutes, do it now."
        ],
        "Mindfulness": [
            "Practice mindful breathing for 5 minutes each day.",
            "Go for a walk without your phone and pay attention to your surroundings."
        ],
        "Health": [
            "Aim for 7-9 hours of quality sleep per night.",
            "Incorporate more whole foods into your diet."
        ]
    }
    
    # Pick a random category and a random suggestion
    random_category = random.choice(list(suggestions.keys()))
    random_suggestion = random.choice(suggestions[random_category])
    
    return {"topic": random_category, "suggestion": random_suggestion}
