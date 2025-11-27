import questionary
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table # Import Table for displaying habits
# Import habit management functions
from features.habits.habits import add_habit, get_all_habits, archive_habit, search_habit
# Import habit logging functions
from features.logs.logs import log_habit_completion, get_log_history, get_weekly_summary_data
# Import analytics functions
from features.analytics.analytics import get_habit_performance_data, get_category_breakdown_data, get_life_balance_index_data, get_monthly_report_data
# Import smart assistant functions
from features.smart_assistant.assistant import get_daily_habit_check_data, get_smart_recommendations_data, get_alerts_data, get_improvement_suggestions_data
# Import data management functions
from features.data_management.data import export_habits_csv_data, export_habits_json_data, get_monthly_report_export_data, import_habits_data, create_backup_data, get_data_validation_results

console = Console()

def display_main_menu():
    welcome_message = Text("Welcome to Habit Tracking & Life Improvement CLI!", style="bold blue")
    console.print(Panel(welcome_message, title="[green]Habit Tracker[/green]", subtitle="[yellow]Main Menu[/yellow]", expand=False))

    choices = [
        "Habit Management",
        "Habit Logging",
        "Analytics & Life Insights",
        "Smart Assistant & Alerts",
        "Data Management & Export",
        "Goals System",
        "Exit"
    ]
    
    return questionary.select(
        "What would you like to do?",
        choices=choices,
        qmark="[?]",
        pointer="[bold blue]->[/bold blue]"
    ).ask()

def habit_management_menu():
    while True:
        console.print(Panel(Text("Habit Management", style="bold green"), title="[green]Habit Management[/green]", expand=False))
        choices = [
            "Add New Habit",
            "View All Habits",
            "Archive Habit",
            "Search Habit",
            "Back to Main Menu"
        ]
        
        choice = questionary.select(
            "What would you like to do with habits?",
            choices=choices,
            qmark="[?]",
            pointer="[bold blue]->[/bold blue]"
        ).ask()

        if choice == "Add New Habit":
            name = questionary.text("What is the name of the habit?").ask()
            if not name:
                console.print("[bold red]Habit name cannot be empty.[/bold red]")
                continue
            category = questionary.select(
                "Select a category:",
                choices=["Health", "Fitness", "Learning", "Productivity", "Personal Development", "Mindfulness", "Social", "Custom"],
            ).ask()
            if category == "Custom":
                category = questionary.text("Enter custom category:").ask()
            frequency = questionary.select(
                "Select the frequency:",
                choices=["Daily", "Weekly"],
            ).ask()
            description = questionary.text("Enter a short description:").ask()
            
            success, message = add_habit(name, category, frequency, description)
            if success:
                console.print(f"[bold green]{message}[/bold green]")
            else:
                console.print(f"[bold red]{message}[/bold red]")

        elif choice == "View All Habits":
            habits = get_all_habits()
            if not habits:
                console.print("[bold red]No habits found. Please add a habit first.[/bold red]")
            else:
                table = Table(title="All Habits")
                table.add_column("Habit Name", style="cyan", no_wrap=True)
                table.add_column("Category", style="magenta")
                table.add_column("Frequency", style="yellow")
                table.add_column("Created On", style="green")
                table.add_column("Status", style="blue")
                for habit in habits:
                    table.add_row(habit["name"], habit["category"], habit["frequency"], habit["created_on"], habit["status"])
                console.print(table)

        elif choice == "Archive Habit":
            habits = get_all_habits()
            active_habit_names = [habit["name"] for habit in habits if habit["status"] == "Active"]
            if not active_habit_names:
                console.print("[bold yellow]No active habits to archive.[/bold yellow]")
                continue
            habit_to_archive = questionary.select(
                "Which habit would you like to archive?",
                choices=active_habit_names
            ).ask()
            if habit_to_archive:
                success, message = archive_habit(habit_to_archive)
                if success:
                    console.print(f"[bold green]{message}[/bold green]")
                else:
                    console.print(f"[bold red]{message}[/bold red]")

        elif choice == "Search Habit":
            keyword = questionary.text("Enter keyword to search for:").ask()
            if not keyword:
                console.print("[bold yellow]Search keyword cannot be empty.[/bold yellow]")
                continue
            found_habits = search_habit(keyword)
            if not found_habits:
                console.print(f"[bold yellow]No habits found matching '{keyword}'.[/bold yellow]")
            else:
                table = Table(title=f"Habits matching '{keyword}'")
                table.add_column("Habit Name", style="cyan", no_wrap=True)
                table.add_column("Category", style="magenta")
                table.add_column("Frequency", style="yellow")
                table.add_column("Created On", style="green")
                table.add_column("Status", style="blue")
                for habit in found_habits:
                    table.add_row(habit["name"], habit["category"], habit["frequency"], habit["created_on"], habit["status"])
                console.print(table)

        elif choice == "Back to Main Menu":
            break

def analytics_menu():
    while True:
        console.print(Panel(Text("Analytics & Life Insights", style="bold green"), title="[green]Analytics[/green]", expand=False))
        choices = [
            "Habit Performance",
            "Category Breakdown",
            "Life Balance Index",
            "Monthly Report",
            "Back to Main Menu"
        ]
        
        choice = questionary.select(
            "Which analytics would you like to see?",
            choices=choices,
            qmark="[?]",
            pointer="[bold blue]->[/bold blue]"
        ).ask()

        if choice == "Habit Performance":
            performance_data = get_habit_performance_data()
            if not performance_data["data"]:
                console.print(f"[bold red]{performance_data['message']}[/bold red]")
            else:
                table = Table(title="Habit Performance")
                table.add_column("Habit", style="cyan")
                table.add_column("Completion Rate", style="magenta")
                table.add_column("Trend", style="yellow")
                for item in performance_data["data"]:
                    table.add_row(item["Habit"], item["Completion Rate"], item["Trend"])
                console.print(table)
                console.print(f"\n[bold green]Best Performing Habit[/bold green]: {performance_data['best_habit']}")
                console.print(f"[bold red]Worst Performing Habit[/bold red]: {performance_data['worst_habit']}")

        elif choice == "Category Breakdown":
            breakdown_data = get_category_breakdown_data()
            if not breakdown_data["data"]:
                console.print(f"[bold red]{breakdown_data['message']}[/bold red]")
            else:
                table = Table(title="Category Breakdown")
                table.add_column("Category", style="cyan")
                table.add_column("Habits Count", style="magenta")
                table.add_column("Total Completions", style="green")
                for item in breakdown_data["data"]:
                    table.add_row(item["Category"], str(item["Habits Count"]), str(item["Total Completions"]))
                console.print(table)

        elif choice == "Life Balance Index":
            lbi_data = get_life_balance_index_data()
            if lbi_data["score"] == 0 and "No habits" in lbi_data["interpretation"]:
                console.print(f"[bold red]{lbi_data['interpretation']}[/bold red]")
            else:
                console.print(Panel(f"Your Life Balance Score is: [bold blue]{lbi_data['score']:.2f} / 100[/bold blue]\n{lbi_data['interpretation']}", title="[bold green]Life Balance Index[/bold green]", expand=False))
                console.print("\n[bold]Recommendations:[/bold]")
                for rec in lbi_data["recommendations"]:
                    console.print(f"- {rec}")

        elif choice == "Monthly Report":
            monthly_report = get_monthly_report_data()
            console.print(f"[bold yellow]{monthly_report['message']}[/bold yellow]")

        elif choice == "Back to Main Menu":
            break

def smart_assistant_menu():
    while True:
        console.print(Panel(Text("Smart Assistant & Alerts", style="bold green"), title="[green]Smart Assistant[/green]", expand=False))
        choices = [
            "Daily Habit Check",
            "Smart Recommendations",
            "Generate Alerts",
            "Improvement Suggestions",
            "Back to Main Menu"
        ]
        
        choice = questionary.select(
            "What would you like to do?",
            choices=choices,
            qmark="[?]",
            pointer="[bold blue]->[/bold blue]"
        ).ask()

        if choice == "Daily Habit Check":
            check_data = get_daily_habit_check_data()
            console.print(Panel("[bold green]Daily Habit Check[/bold green]", expand=False))
            if check_data["completed"]:
                console.print("\n[bold]Completed Today:[/bold]")
                for habit in check_data["completed"]:
                    console.print(f"- [green]{habit}[/green]")
            if check_data["missed"]:
                console.print("\n[bold]Pending for Today:[/bold]")
                for habit in check_data["missed"]:
                    console.print(f"- [yellow]{habit}[/yellow]")
            if check_data["streak_warnings"]:
                console.print("\n[bold red]Streak Warnings![/bold red] Don't forget these:")
                for warning in check_data["streak_warnings"]:
                    console.print(f"- {warning}")
            if check_data["tip"]:
                console.print(f"\n[bold cyan]Quick Tip of the Day:[/bold cyan] {check_data['tip']}")
            if not any([check_data["completed"], check_data["missed"], check_data["streak_warnings"], check_data["tip"]]):
                console.print(f"[bold yellow]{check_data['message']}[/bold yellow]")

        elif choice == "Smart Recommendations":
            rec_data = get_smart_recommendations_data()
            console.print(Panel("[bold blue]Smart Recommendations[/bold blue]", expand=False))
            if rec_data["recommendations"]:
                for rec in rec_data["recommendations"]:
                    console.print(f"- {rec}")
            else:
                console.print(f"[bold yellow]{rec_data['message']}[/bold yellow]")

        elif choice == "Generate Alerts":
            alerts_data = get_alerts_data()
            console.print(Panel("[bold red]System Alerts[/bold red]", expand=False))
            if alerts_data["alerts"]:
                for alert in alerts_data["alerts"]:
                    console.print(f"- {alert}")
            else:
                console.print(f"[bold yellow]{alerts_data['message']}[/bold yellow]")

        elif choice == "Improvement Suggestions":
            suggest_data = get_improvement_suggestions_data()
            console.print(Panel("[bold magenta]Improvement Suggestions[/bold magenta]", expand=False))
            console.print(f"[bold]Topic: {suggest_data['topic']}[/bold]")
            console.print(f"- {suggest_data['suggestion']}")

        elif choice == "Back to Main Menu":
            break

def data_management_menu():
    while True:
        console.print(Panel(Text("Data Management & Export", style="bold green"), title="[green]Data Management[/green]", expand=False))
        choices = [
            "Export Habits (CSV)",
            "Export Habits (JSON)",
            "Export Monthly Report",
            "Import Habits",
            "Create Backup",
            "Data Validation",
            "Back to Main Menu"
        ]
        
        choice = questionary.select(
            "What would you like to do with your data?",
            choices=choices,
            qmark="[?]",
            pointer="[bold blue]->[/bold blue]"
        ).ask()

        if choice == "Export Habits (CSV)":
            csv_content, filename = export_habits_csv_data()
            if csv_content:
                # For CLI, save to file. For web, provide for download.
                with open(filename, "w", newline="") as f:
                    f.write(csv_content)
                console.print(f"[bold green]Habits exported successfully to {filename}[/bold green]")
            else:
                console.print(f"[bold red]{filename}[/bold red]") # filename now contains error message

        elif choice == "Export Habits (JSON)":
            json_content, filename = export_habits_json_data()
            if json_content:
                # For CLI, save to file. For web, provide for download.
                with open(filename, "w") as f:
                    f.write(json_content)
                console.print(f"[bold green]Habits exported successfully to {filename}[/bold green]")
            else:
                console.print(f"[bold red]{filename}[/bold red]") # filename now contains error message

        elif choice == "Export Monthly Report":
            report_data = get_monthly_report_export_data()
            console.print(f"[bold yellow]{report_data['message']}[/bold yellow]")

        elif choice == "Import Habits":
            file_path = questionary.text("Enter the path to the habits file to import:").ask()
            if not file_path:
                console.print("[bold red]File path cannot be empty.[/bold red]")
                continue
            if not os.path.exists(file_path):
                console.print("[bold red]File not found.[/bold red]")
                continue

            file_type = None
            if file_path.endswith(".csv"):
                file_type = "csv"
            elif file_path.endswith(".json"):
                file_type = "json"
            else:
                console.print("[bold red]Unsupported file format. Only .csv and .json are supported.[/bold red]")
                continue
            
            file_content = ""
            try:
                with open(file_path, "r") as f:
                    file_content = f.read()
            except Exception as e:
                console.print(f"[bold red]Error reading file: {e}[/bold red]")
                continue

            success, message = import_habits_data(file_content, file_type)
            if success:
                console.print(f"[bold green]{message}[/bold green]")
            else:
                console.print(f"[bold red]{message}[/bold red]")

        elif choice == "Create Backup":
            backup_bytes, filename = create_backup_data()
            if backup_bytes:
                # create_backup_data already saves to disk, just print success
                console.print(f"[bold green]Backup created successfully: {BACKUP_DIR}/{filename}[/bold green]")
            else:
                console.print(f"[bold red]{filename}[/bold red]") # filename now contains error message

        elif choice == "Data Validation":
            validation_results = get_data_validation_results()
            if validation_results["status"] == "success":
                console.print(f"[bold green]{validation_results['messages'][0]}[/bold green]")
            else:
                for msg in validation_results["messages"]:
                    console.print(f"[bold yellow]{msg}[/bold yellow]") # Warnings/Errors

        elif choice == "Back to Main Menu":
            break

def habit_logging_menu():
    while True:
        console.print(Panel(Text("Habit Logging", style="bold green"), title="[green]Habit Logging[/green]", expand=False))
        choices = [
            "Log Habit Completion",
            "View Log History",
            "Weekly Summary",
            "Back to Main Menu"
        ]

        choice = questionary.select(
            "What would you like to do with logs?",
            choices=choices,
            qmark="[?]",
            pointer="[bold blue]->[/bold blue]"
        ).ask()

        if choice == "Log Habit Completion":
            habits = get_all_habits() # Re-using get_all_habits from features.habits
            active_habit_names = [habit["name"] for habit in habits if habit["status"] == "Active"]
            if not active_habit_names:
                console.print("[bold yellow]No active habits to log.[/bold yellow]")
                continue
            selected_habit_name = questionary.select(
                "Which habit have you completed?",
                choices=active_habit_names
            ).ask()
            if selected_habit_name:
                success, message = log_habit_completion(selected_habit_name)
                if success:
                    console.print(f"[bold green]{message}[/bold green]")
                else:
                    console.print(f"[bold red]{message}[/bold red]")

        elif choice == "View Log History":
            logs = get_log_history()
            if not logs:
                console.print("[bold yellow]No habit logs to display.[/bold yellow]")
            else:
                table = Table(title="Habit Log History")
                table.add_column("Habit Name", style="cyan", no_wrap=True)
                table.add_column("Date Completed", style="green")
                for log_entry in logs:
                    table.add_row(log_entry["habit_name"], log_entry["date"].strftime("%Y-%m-%d"))
                console.print(table)

        elif choice == "Weekly Summary":
            summary_data = get_weekly_summary_data()
            if not summary_data:
                console.print("[bold yellow]No active habits with logs in the last week to summarize.[/bold yellow]")
            else:
                table = Table(title="Weekly Habit Summary (Last 7 Days)")
                table.add_column("Habit Name", style="cyan")
                table.add_column("Completed", style="green", justify="center")
                table.add_column("Missed", style="red", justify="center")
                table.add_column("Consistency", style="magenta", justify="center")
                table.add_column("Current Streak", style="blue", justify="center")
                table.add_column("Longest Streak", style="yellow", justify="center")
                for row in summary_data:
                    table.add_row(
                        row["Habit Name"],
                        str(row["Completed"]),
                        str(row["Missed"]),
                        row["Consistency"],
                        str(row["Current Streak"]),
                        str(row["Longest Streak"])
                    )
                console.print(table)

        elif choice == "Back to Main Menu":
            break

def goals_menu():
    console.print(Panel(Text("Goals System", style="bold green"), title="[green]Goals[/green]", expand=False))
    # Placeholder for goals logic
    console.print("Goals system features will be implemented here.")
    input("Press Enter to return to main menu...")

def main():
    while True:
        choice = display_main_menu()

        if choice == "Habit Management":
            habit_management_menu()
        elif choice == "Habit Logging":
            habit_logging_menu()
        elif choice == "Analytics & Life Insights":
            analytics_menu()
        elif choice == "Smart Assistant & Alerts":
            smart_assistant_menu()
        elif choice == "Data Management & Export":
            data_management_menu()
        elif choice == "Goals System":
            goals_menu()
        elif choice == "Exit":
            console.print(Panel(Text("Goodbye!", style="bold magenta"), title="[red]Exiting[/red]", expand=False))
            break
        else:
            console.print("[red]Invalid choice. Please try again.[/red]")

if __name__ == "__main__":
    main()
