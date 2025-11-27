import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import os
from collections import Counter
import io # Needed for file operations

import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


# Import refactored functions from feature modules
from utils.data_loader import get_habit_data_raw, get_logs_data_raw, get_all_habits_as_dict, HABITS_FILE, LOGS_FILE, ensure_file_exists
from utils.calculations import calculate_completion_rate, get_streak_data

# Import functions from specific feature files
from features.habits.habits import add_habit, get_all_habits, archive_habit, search_habit
from features.logs.logs import log_habit_completion, get_log_history, get_weekly_summary_data
from features.analytics.analytics import get_habit_performance_data, get_category_breakdown_data, get_life_balance_index_data, get_monthly_report_data as get_monthly_report_analytics_data
from features.smart_assistant.assistant import get_daily_habit_check_data, get_smart_recommendations_data, get_alerts_data, get_improvement_suggestions_data
from features.data_management.data import export_habits_csv_data, export_habits_json_data, get_monthly_report_export_data, import_habits_data, create_backup_data, get_data_validation_results

# --- Page Configuration ---
st.set_page_config(
    page_title="Habit Tracker Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom CSS for Styling ---
st.markdown("""
<style>
.main-header {
    font-size: 3em;
    color: #4CAF50;
    text-align: center;
    font-weight: bold;
    margin-bottom: 30px;
    text-shadow: 2px 2px 5px rgba(0,0,0,0.2);
}
.stApp {
    background-color: #f0f2f6;
}
.stCard {
    box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
    transition: 0.3s;
    border-radius: 5px;
    background-color: white;
    padding: 20px;
    margin-bottom: 20px;
}
.stCard:hover {
    box-shadow: 0 8px 16px 0 rgba(0,0,0,0.2);
}
.metric-value {
    font-size: 2.5em;
    font-weight: bold;
    color: #333333;
}
.metric-label {
    font-size: 1.2em;
    color: #666666;
}
.progress-bar-container {
    padding: 10px 0;
}
.progress-bar-label {
    font-weight: bold;
    margin-bottom: 5px;
}
.stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
  font-size:1.2rem;
}
</style>
""", unsafe_allow_html=True)

# --- Main Dashboard Layout ---
st.markdown("<h1 class='main-header'>✨ Habit Tracker Dashboard ✨</h1>", unsafe_allow_html=True)

# Fetch all data once (Streamlit's caching handles re-runs efficiently)
@st.cache_data
def get_all_app_data():
    """Fetches all raw data for the app."""
    return get_habit_data_raw(), get_logs_data_raw(), get_all_habits_as_dict()

all_habits_raw, all_logs_raw, all_habits_dict = get_all_app_data()


# --- Sidebar Navigation ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", 
    ["Dashboard", "Habit Management", "Habit Logging", 
     "Analytics & Insights", "Smart Assistant", "Data Management", 
     "Goals System (WIP)"],
    index=0
)

if page == "Dashboard":
    # --- Balance Section (Lifestyle Summary) ---
    st.markdown("---")
    st.subheader("🧭 Lifestyle Summary")
    
    # Use the get_life_balance_index_data from analytics module
    life_balance_results = get_life_balance_index_data()
    life_balance_score = life_balance_results["score"]
    life_balance_interpretation = life_balance_results["interpretation"]
    
    total_current_streaks = 0
    total_longest_streaks = 0
    for habit_name in all_habits_dict.keys():
        current, longest = get_streak_data(habit_name, all_logs_raw)
        total_current_streaks += current
        total_longest_streaks += longest

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"<div class='stCard'><div class='metric-label'>Overall Life Balance</div><div class='metric-value'>{life_balance_score:.0f}/100</div><small>{life_balance_interpretation}</small></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='stCard'><div class='metric-label'>Total Current Streaks</div><div class='metric-value'>{total_current_streaks}</div></div>", unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div class='stCard'><div class='metric-label'>Total Longest Streaks</div><div class='metric-value'>{total_longest_streaks}</div></div>", unsafe_allow_html=True)

    # --- Category Progress ---
    st.markdown("---")
    st.subheader("📈 Category Progress")
    
    category_breakdown_results = get_category_breakdown_data()
    if category_breakdown_results and category_breakdown_results["data"]:
        category_progress_data = {item["Category"]: item["Total Completions"] / (item["Habits Count"] * 7) * 100 # Assuming daily habits for simplicity in dashboard progress, needs refinement
                                  for item in category_breakdown_results["data"] if item["Habits Count"] > 0}
        
        cols = st.columns(len(category_progress_data) if category_progress_data else 1) # Ensure at least one column
        for i, (category, progress_value) in enumerate(category_progress_data.items()):
            with cols[i]:
                st.markdown(f"<div class='progress-bar-label'>{category}</div>", unsafe_allow_html=True)
                st.progress(min(progress_value / 100, 1.0)) # Streamlit progress max is 1.0
    else:
        st.info(category_breakdown_results.get("message", "No habit categories to display progress for."))

    # --- Recent Habit Logs ---
    st.markdown("---")
    st.subheader("📋 Recent Habit Logs")

    logs_history = get_log_history()
    if logs_history:
        df_logs = pd.DataFrame(logs_history)
        df_logs["date"] = df_logs["date"].dt.strftime("%Y-%m-%d") # Format date for display
        df_logs.columns = ["Habit Name", "Date Completed"]
        
        st.dataframe(df_logs.head(10), use_container_width=True, hide_index=True)
    else:
        st.info("No recent habit logs to display.")

    st.markdown("---")
    st.caption("Developed with ❤️ using Streamlit by your Gemini Assistant")

elif page == "Habit Management":
    st.header("💪 Habit Management")
    st.markdown("Manage your daily habits: Add new ones, view your list, archive old ones, or search for specifics.")

    tab1, tab2, tab3, tab4 = st.tabs(["Add New", "View All", "Archive", "Search"])

    with tab1:
        st.subheader("Add New Habit")
        with st.form("add_habit_form"):
            new_habit_name = st.text_input("Habit Name", key="new_habit_name")
            categories = ["Health", "Fitness", "Learning", "Productivity", "Personal Development", "Mindfulness", "Social", "Custom"]
            new_habit_category = st.selectbox("Category", options=categories, key="new_habit_category")
            if new_habit_category == "Custom":
                new_habit_category = st.text_input("Enter Custom Category", key="custom_habit_category")
            new_habit_frequency = st.selectbox("Frequency", options=["Daily", "Weekly"], key="new_habit_frequency")
            new_habit_description = st.text_area("Description", key="new_habit_description")
            
            submitted = st.form_submit_button("Add Habit")
            if submitted:
                if new_habit_name and new_habit_category and new_habit_frequency and new_habit_description:
                    success, message = add_habit(new_habit_name, new_habit_category, new_habit_frequency, new_habit_description)
                    if success:
                        st.success(message)
                        st.session_state["refresh_data"] = True # Trigger data refresh
                    else:
                        st.error(message)
                else:
                    st.warning("Please fill all habit details.")

    with tab2:
        st.subheader("View All Habits")
        habits_list = get_all_habits()
        if habits_list:
            df_habits = pd.DataFrame(habits_list)
            st.dataframe(df_habits, use_container_width=True)
        else:
            st.info("No habits to display. Add one using the 'Add New' tab.")

    with tab3:
        st.subheader("Archive Habit")
        habits_list = get_all_habits()
        active_habits = [h["name"] for h in habits_list if h["status"] == "Active"]
        if active_habits:
            habit_to_archive = st.selectbox("Select habit to archive", options=active_habits, key="archive_habit_select")
            if st.button("Archive Selected Habit"):
                success, message = archive_habit(habit_to_archive)
                if success:
                    st.success(message)
                    st.session_state["refresh_data"] = True
                else:
                    st.error(message)
        else:
            st.info("No active habits to archive.")

    with tab4:
        st.subheader("Search Habit")
        search_keyword = st.text_input("Enter keyword to search", key="search_habit_keyword")
        if st.button("Search"):
            if search_keyword:
                found_habits = search_habit(search_keyword)
                if found_habits:
                    df_found_habits = pd.DataFrame(found_habits)
                    st.dataframe(df_found_habits, use_container_width=True)
                else:
                    st.info(f"No habits found matching '{search_keyword}'.")
            else:
                st.warning("Please enter a keyword to search.")

elif page == "Habit Logging":
    st.header("📝 Habit Logging")
    st.markdown("Log your habit completions, view your history, or see a weekly summary.")

    tab1, tab2, tab3 = st.tabs(["Log Completion", "View History", "Weekly Summary"])

    with tab1:
        st.subheader("Log Habit Completion")
        habits_list = get_all_habits()
        active_habits = [h["name"] for h in habits_list if h["status"] == "Active"]
        if active_habits:
            habit_to_log = st.selectbox("Select habit to log as completed today", options=active_habits, key="log_habit_select")
            if st.button("Log Habit Completion"):
                success, message = log_habit_completion(habit_to_log)
                if success:
                    st.success(message)
                    st.session_state["refresh_data"] = True
                else:
                    st.error(message)
        else:
            st.info("No active habits to log.")

    with tab2:
        st.subheader("View Log History")
        logs_history = get_log_history()
        if logs_history:
            df_logs = pd.DataFrame(logs_history)
            df_logs["date"] = df_logs["date"].dt.strftime("%Y-%m-%d")
            st.dataframe(df_logs, use_container_width=True)
        else:
            st.info("No habit logs to display.")

    with tab3:
        st.subheader("Weekly Summary")
        weekly_summary = get_weekly_summary_data()
        if weekly_summary:
            df_summary = pd.DataFrame(weekly_summary)
            st.dataframe(df_summary, use_container_width=True)
        else:
            st.info("No weekly summary available.")

elif page == "Analytics & Insights":
    st.header("📊 Analytics & Life Insights")
    st.markdown("Dive deep into your habit data and gain valuable insights.")

    tab1, tab2, tab3, tab4 = st.tabs(["Habit Performance", "Category Breakdown", "Life Balance Index", "Monthly Report"])

    with tab1:
        st.subheader("Habit Performance")
        performance_results = get_habit_performance_data()
        if performance_results["data"]:
            df_performance = pd.DataFrame(performance_results["data"])
            # Remove RawCompletionRate before display if not needed by user
            if "RawCompletionRate" in df_performance.columns:
                df_performance = df_performance.drop(columns=["RawCompletionRate"])
            st.dataframe(df_performance, use_container_width=True)
            st.markdown(f"**Best Performing Habit**: {performance_results['best_habit']}")
            st.markdown(f"**Worst Performing Habit**: {performance_results['worst_habit']}")
        else:
            st.info(performance_results["message"])

    with tab2:
        st.subheader("Category Breakdown")
        breakdown_results = get_category_breakdown_data()
        if breakdown_results["data"]:
            df_breakdown = pd.DataFrame(breakdown_results["data"])
            st.dataframe(df_breakdown, use_container_width=True)
        else:
            st.info(breakdown_results["message"])

    with tab3:
        st.subheader("Life Balance Index")
        lbi_results = get_life_balance_index_data()
        st.metric(label="Your Life Balance Score", value=f"{lbi_results['score']:.2f} / 100")
        st.info(lbi_results["interpretation"])
        if lbi_results["recommendations"]:
            st.subheader("Recommendations")
            for rec in lbi_results["recommendations"]:
                st.markdown(f"- {rec}")
        if lbi_results["score"] == 0 and "No habits" in lbi_results["interpretation"]:
            st.warning("Add some habits and log them to see your Life Balance Index!")

    with tab4:
        st.subheader("Monthly Report")
        monthly_report_message = get_monthly_report_analytics_data()
        st.info(monthly_report_message["message"])

elif page == "Smart Assistant":
    st.header("🤖 Smart Assistant")
    st.markdown("Receive smart recommendations, daily checks, and alerts to improve your habits.")

    tab1, tab2, tab3, tab4 = st.tabs(["Daily Check", "Recommendations", "Alerts", "Suggestions"])

    with tab1:
        st.subheader("Daily Habit Check")
        daily_check_data = get_daily_habit_check_data()
        if daily_check_data["message"] == "No habits defined.":
            st.info(daily_check_data["message"])
        else:
            if daily_check_data["completed"]:
                st.success("🎉 Completed Today:")
                for habit in daily_check_data["completed"]:
                    st.markdown(f"- {habit}")
            if daily_check_data["missed"]:
                st.warning("⏳ Pending for Today:")
                for habit in daily_check_data["missed"]:
                    st.markdown(f"- {habit}")
            if daily_check_data["streak_warnings"]:
                st.error("🚨 Streak Warnings!")
                for warning in daily_check_data["streak_warnings"]:
                    st.markdown(f"- {warning}")
            st.info(f"💡 Quick Tip of the Day: {daily_check_data['tip']}")

    with tab2:
        st.subheader("Smart Recommendations")
        rec_data = get_smart_recommendations_data()
        if rec_data["recommendations"]:
            for rec in rec_data["recommendations"]:
                st.markdown(f"- {rec}")
        else:
            st.info(rec_data["message"])

    with tab3:
        st.subheader("System Alerts")
        alerts_data = get_alerts_data()
        if alerts_data["alerts"]:
            for alert in alerts_data["alerts"]:
                st.warning(alert)
        else:
            st.success(alerts_data["message"])

    with tab4:
        st.subheader("Improvement Suggestions")
        suggest_data = get_improvement_suggestions_data()
        st.markdown(f"**Topic**: {suggest_data['topic']}")
        st.info(suggest_data["suggestion"])

elif page == "Data Management":
    st.header("🗄️ Data Management")
    st.markdown("Manage your habit data: Export to CSV/JSON, import new habits, create backups, or validate data integrity.")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Export CSV", "Export JSON", "Export Monthly Report", "Import Habits", "Create Backup", "Data Validation"])

    with tab1:
        st.subheader("Export Habits to CSV")
        csv_content, filename = export_habits_csv_data()
        if csv_content:
            st.download_button(
                label="Download Habits as CSV",
                data=csv_content,
                file_name=filename,
                mime="text/csv",
                key="download_csv"
            )
        else:
            st.info(filename) # filename now contains error message

    with tab2:
        st.subheader("Export Habits to JSON")
        json_content, filename = export_habits_json_data()
        if json_content:
            st.download_button(
                label="Download Habits as JSON",
                data=json_content,
                file_name=filename,
                mime="application/json",
                key="download_json"
            )
        else:
            st.info(filename) # filename now contains error message

    with tab3:
        st.subheader("Export Monthly Report")
        report_message = get_monthly_report_export_data()
        st.info(report_message["message"])
        st.warning("This is a placeholder. Full report generation will be implemented later.")

    with tab4:
        st.subheader("Import Habits")
        uploaded_file = st.file_uploader("Choose a CSV or JSON file", type=["csv", "json"], key="import_habits_uploader")
        if uploaded_file is not None:
            file_type = uploaded_file.name.split(".")[-1]
            file_content = uploaded_file.getvalue().decode("utf-8")
            if st.button("Import Habits Data"):
                success, message = import_habits_data(file_content, file_type)
                if success:
                    st.success(message)
                    st.session_state["refresh_data"] = True
                else:
                    st.error(message)

    with tab5:
        st.subheader("Create Backup")
        if st.button("Create and Download Backup"):
            backup_bytes, filename = create_backup_data()
            if backup_bytes:
                st.download_button(
                    label="Download Backup (.zip)",
                    data=backup_bytes,
                    file_name=filename,
                    mime="application/zip",
                    key="download_backup"
                )
                st.success(f"Backup created: {filename} (also saved locally)")
                st.session_state["refresh_data"] = True
            else:
                st.error(filename)

    with tab6:
        st.subheader("Data Validation")
        if st.button("Run Data Validation"):
            validation_results = get_data_validation_results()
            if validation_results["status"] == "success":
                st.success(validation_results["messages"][0])
            else:
                for msg in validation_results["messages"]:
                    st.warning(msg) # Display warnings/errors

elif page == "Goals System (WIP)":
    st.header("🎯 Goals System")
    st.info("The Goals System is currently under development. Stay tuned for updates!")

# Universal data refresh mechanism
if "refresh_data" not in st.session_state:
    st.session_state["refresh_data"] = False

if st.session_state["refresh_data"]:
    st.session_state["refresh_data"] = False
    st.experimental_rerun()