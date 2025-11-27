from datetime import datetime, timedelta
from collections import Counter
from utils.data_loader import get_habit_data_raw, get_logs_data_raw, get_all_habits_as_dict
from utils.calculations import calculate_completion_rate

# Placeholder for console output for web compatibility.
class WebConsole:
    def print(self, *args, **kwargs):
        pass

console = WebConsole()

def get_habit_performance_data():
    """Returns habit performance analytics as a list of dictionaries."""
    habits = get_all_habits_as_dict()
    logs = get_logs_data_raw()

    if not habits:
        return {"message": "No habits defined.", "data": []}

    habit_performance = []
    for habit_name, habit_data in habits.items():
        completion_rate = calculate_completion_rate(habit_name, habits, logs)
        
        # Trend calculation (simple version)
        logs_last_7_days = [log for log in logs if log["habit_name"] == habit_name and (datetime.now().date() - log["date"].date()).days <= 7]
        logs_prev_7_days = [log for log in logs if log["habit_name"] == habit_name and 7 < (datetime.now().date() - log["date"].date()).days <= 14]
        
        trend = "Stable"
        if len(logs_last_7_days) > len(logs_prev_7_days):
            trend = "Improving"
        elif len(logs_last_7_days) < len(logs_prev_7_days):
            trend = "Declining"
            
        habit_performance.append({
            "Habit": habit_name, 
            "Completion Rate": f"{completion_rate:.2f}%", 
            "Trend": trend,
            "RawCompletionRate": completion_rate # For sorting best/worst
        })

    if not habit_performance:
        return {"message": "No data to show for habit performance.", "data": []}
        
    sorted_habits = sorted(habit_performance, key=lambda x: x["RawCompletionRate"], reverse=True)
    best_habit = sorted_habits[0]["Habit"] if sorted_habits else "N/A"
    worst_habit = sorted_habits[-1]["Habit"] if sorted_habits else "N/A"

    return {
        "message": "Habit performance data retrieved.", 
        "data": habit_performance,
        "best_habit": best_habit,
        "worst_habit": worst_habit
    }


def get_category_breakdown_data():
    """Returns a breakdown of habits by category as a list of dictionaries."""
    habits = get_all_habits_as_dict()
    logs = get_logs_data_raw()

    if not habits:
        return {"message": "No habits defined.", "data": []}

    category_completion = Counter()
    category_count = Counter()

    for habit_name, habit_data in habits.items():
        category = habit_data.get("category", "N/A")
        category_count[category] += 1
        
        for log in logs:
            if log["habit_name"] == habit_name:
                category_completion[category] += 1

    category_data = []
    for category, count in category_count.items():
        category_data.append({
            "Category": category, 
            "Habits Count": count, 
            "Total Completions": category_completion[category]
        })

    if not category_count:
        return {"message": "No categories to display.", "data": []}
    else:
        return {"message": "Category breakdown data retrieved.", "data": category_data}

def get_life_balance_index_data():
    """Calculates and returns the Life Balance Index data."""
    habits = get_all_habits_as_dict()
    logs = get_logs_data_raw()

    weights = {
        "Health": 25, "Productivity": 25, "Learning": 20, 
        "Personal Development": 20, "Social": 10
    }

    if not habits:
        return {"score": 0, "interpretation": "No habits to calculate Life Balance Index.", "recommendations": []}

    category_scores = {cat: 0.0 for cat in weights}
    category_habit_count = {cat: 0 for cat in weights}

    for habit_name, habit_data in habits.items():
        category = habit_data.get("category")
        if category in weights:
            category_habit_count[category] += 1

    for category in category_scores:
        total_rate = 0.0
        if category_habit_count[category] > 0:
            for habit_name, habit_data in habits.items():
                if habit_data.get("category") == category:
                    total_rate += calculate_completion_rate(habit_name, habits, logs)
            category_scores[category] = total_rate / category_habit_count[category]

    total_weighted_score = sum(category_scores[cat] * (weights[cat] / 100) for cat in weights)
    
    interpretation = ""
    if total_weighted_score >= 80:
        interpretation = "Excellent! Your life is well-balanced."
    elif total_weighted_score >= 60:
        interpretation = "Good, but there's room for improvement."
    else:
        interpretation = "Needs attention. Focus on neglected areas."

    recommendations = []
    if category_scores:
        sorted_scores = sorted(category_scores.items(), key=lambda x: x[1])
        recommendations.append(f"Focus more on {sorted_scores[0][0]}, your weakest area.")
        recommendations.append(f"Keep up the great work in {sorted_scores[-1][0]}!")

    return {
        "score": total_weighted_score, 
        "interpretation": interpretation, 
        "recommendations": recommendations,
        "category_scores": category_scores # Added for web app display
    }
    
def get_monthly_report_data():
    """Returns data for a monthly report (placeholder)."""
    return {"message": "Monthly Report feature is under development."}
