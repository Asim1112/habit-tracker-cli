# Habit Tracking & Life Improvement CLI

# 🚀 Project Idea: **Habit Tracking & Life Improvement CLI**

A professional CLI application to track habits, analyze life patterns, set goals, and receive smart recommendations to improve daily productivity and well-being.

## **📋 7-Day Learning Journey (Self-Improvement Edition)**

# **Day 1: Setup & Foundation**

### **Step 1: Install gemini cli and explore important commands**

- Install Node.js
- `npm install -g @google/gemini-cli`
- Test Commands: `/help`, `/tools`, `/memory list`, `/memory add <tag>`
- Create global `gemini.md`:
    
    `gemini /memory add "My global habit tracker context"`
    

## 🧭 General Rules

- Use clean and simple code
- Always validate user input
- Ask for confirmation before modifying files
- Keep functions small and modular

## 🛠️ Coding Style

- Descriptive variable names
- No unnecessary complexity
- Use comments when logic isn't obvious
- Follow Pythonic conventions

### **Step 2: Create Project**

```
mkdir habit-tracker
cd habit-tracker

```

Install UV:

```
pip install uv
# OR
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

```

Setup project:

```
uv init
uv venv
.venv\Scripts\activate
uv add rich questionary

```

### **Step 3: Create Main GEMINI.md**

Create `GEMINI.md` in project root:

# Habit Tracking & Life Improvement CLI

## Project Overview

A professional CLI app for tracking daily habits, analyzing consistency, building streaks, generating smart recommendations, and improving your lifestyle through actionable insights.

## Core Features

- Habit management (create, log, complete, view)
- Daily/weekly progress reports
- Streak tracking
- Habit consistency analytics
- Smart life improvement recommendations
- Goals system (e.g., “exercise 20 days this month”)
- Data export (CSV/JSON)
- Simple web dashboard with Streamlit

## Tech Stack

- **Python 3.11+**
- **CLI Framework**: Questionary
- **UI Library**: Rich
- **Storage**: Plain text files
- **Package Manager**: UV

## **Project Structure**

habit-tracker/
├── [main.py]
├── database/
│   ├── habits.txt
│   ├── logs.txt
│   └── goals.txt
└── features/
├── habits/
│   ├── [GEMINI.md]
│   └── [habits.py]
├── analytics/
│   ├── [GEMINI.md]
│   └── [analytics.py]
├── smart_assistant/
│   ├── [GEMINI.md]
│   └── [assistant.py]
├── data_management/
│   ├── [GEMINI.md]
│   └── [data.py]
└── goals/
├── [GEMINI.md]
└── [goals.py]

## Habit Categories

- Health
- Fitness
- Learning
- Productivity
- Personal Development
- Mindfulness
- Social
- Custom

# CLI Interaction

Questionary = input UI

Rich = tables, panels, streak displays, color-coded analytics

## Prompt for Gemini

“Generate the complete main.py file."

**Run:**

`gemini`

**Prompt:**

"Read all gemini.md files and initialize my habit tracker project."

**Save:**

`gemini /save features/init`

# **Day 2: Habit Management**

Create: `features/habits/GEMINI.md`

# Day 2: Habit Management System

## Goal

Create, view, and manage daily habits.

## Learning Focus

- File operations
- Validations
- Habit models
- User-friendly CLI design

## Habit Concepts

- **Habit**: A repeated daily/weekly activity
- **Streak**: Consecutive days of completion
- **Consistency Rate**: How often habit is performed
- **Category**: Grouping habits

## Features to Build

### 1. Add New Habit

Flow:

1. Ask habit name
2. Ask category
3. Choose frequency (Daily / Weekly)
4. Ask habit description
5. Save to `habits.txt`

### 2. View All Habits

Show table:

- Habit Name
- Category
- Frequency
- Created On
- Status (Active/Archived)

### 3. Archive Habit

Marks habit inactive.

### 4. Search Habit

Search by keyword.

## Success Criteria

✅ Can add habits

✅ Can view habits

✅ Habits saved properly

✅ Categories color-coded

✅ Simple, clean UI

## Prompt for Gemini

“Build habit management system from @features/habits/GEMINI.md”

**Save:**

`gemini /save features/habits`

# **Day 3: Habit Logging**

Create: `features/logs/GEMINI.md`

# Day 3: Habit Logging

## Goal

Allow user to complete habits daily and store logs.

## Learning Focus

- Log creation
- Date handling
- Habit completion rules
- Streak calculations

## Features to Build

### 1. Log Habit Completion

Flow:

1. Select habit
2. Confirm completion
3. Automatically record date
4. Prevent duplicate logs for same day

### 2. View Log History

Show:

- Habit name
- Date
- Description
- Status

### 3. Weekly Summary

- Total habits completed
- Missed habits
- Consistency score
- Streaks

### 4. Streak System

Calculate:

- Current streak
- Longest streak
- Streak breaks

## Success Criteria

✅ Logs saved

✅ Prevent double logging

✅ Weekly summary works

✅ Streaks calculated

**Prompt:**

“Add habit logging features @features/logs/GEMINI.md”

**Save:**

`gemini /save features/logs`

# **Day 4: Analytics & Life Insights**

Create: `features/analytics/GEMINI.md`

# Day 4: Habit Analytics Engine

## Goal

Analyze habit performance and lifestyle patterns.

## Learning Focus

- Data aggregation
- Trend detection
- Insight generation

## Analytics Concepts

- **Consistency Rate**
- **Habit Strength Score**
- **Category Performance**
- **Life Balance Index**

## Features to Build

### 1. Habit Performance

- Completion rates
- Trend (improving/declining)
- Best & worst habits

### 2. Category Breakdown

- Health
- Fitness
- Learning
- Productivity
- Mindfulness
- Etc.

### 3. Life Balance Index (0–100)

Weights:

- Health = 25
- Productivity = 25
- Learning = 20
- Personal Development = 20
- Social = 10

Display:

- Score
- Interpretation
- Recommendations

### 4. Monthly Report

- Completion rates
- Streaks
- Category performance
- Predictions

## Success Criteria

✅ Shows performance

✅ Generates insights

✅ Displays category breakdown

✅ Computes life balance score

**Prompt:**

“Build habit analytics engine from @features/analytics/GEMINI.md”

**Save:**

`gemini /save features/analytics`

# **Day 5: Smart Assistant & Alerts**

Create: `features/smart_assistant/GEMINI.md`

# Day 5: Smart Life Improvement Assistant

## Goal

Provide smart habit recommendations and alerts.

## Learning Focus

- Rule-based intelligence
- Pattern analysis
- Behavioral nudges

## Features to Build

### 1. Daily Habit Check

Display:

- Habits completed today
- Missed habits
- Streak warnings
- Quick tip of the day

### 2. Smart Recommendations

Examples:

- “You consistently miss your morning workout. Try moving it to evening.”
- “Your reading streak is strong! Increase your reading goal by 10%.”
- “You skipped 3 mindfulness days. Take a 5-minute break now.”

### 3. Alerts

- Streak break alerts
- Declining performance alerts
- Low-consistency habit alerts
- Inactive habits reminders

### 4. Improvement Suggestions

- Sleep improvement tips
- Productivity hacks
- Time management recommendations

## Success Criteria

✅ Daily check works

✅ Alerts appear

✅ Suggestions are relevant

✅ Logic reads real habit data

**Prompt:**

“Add smart assistant features from @features/smart_assistant/GEMINI.md”

**Save:**

`gemini /save features/smart_assistant`

# **Day 6: Data Management & Export**

Create: `features/data_management/GEMINI.md`

# Day 6: Data Management

## Goal

Backup and export habit data like a professional system.

## Learning Focus

- CSV / JSON export
- Backups
- Import logs
- Data validation

## Features to Build

### 1. Export Habits

- CSV
- JSON

### 2. Export Monthly Report

Includes:

- All habits
- Logs
- Analytics
- Scores
- Recommendations

### 3. Import Habits

- Validate format
- Prevent duplicates
- Show summary

### 4. Backup System

- Timestamped zip backups
- Keep last 10 backups

### 5. Data Validation

- Missing logs
- Corrupted entries
- Fix suggestions

## Success Criteria

✅ Export works

✅ Import works

✅ Backups generated

✅ Data integrity checked

**Prompt:**

“Add data management features @features/data_management/GEMINI.md”

**Save:**

`gemini /save features/data_management`

# **Day 7: Web Dashboard & Final Polish**

## Goal

Create a polished, simple habit dashboard.

## Tech: Streamlit

### Display:

### 🟩 **Balance Section (Lifestyle Summary)**

- Overall life balance score
- Streak totals
- Best categories

### 🟦 **Category Progress**

- Learning
- Fitness
- Health
- Productivity
- Mindfulness

Progress bars (Rich colors):

- Green: strong
- Yellow: moderate
- Red: needs improvement

### 🟪 **Recent Habit Logs**

Table showing last 10 logs:

- Date
- Habit
- Status
- Notes

### Styling

- Card-based layout
- 1200px centered
- Clean font
- White backgrounds
- Shadows
- Responsive

# 🎉 **Student Success Path**

By the end of 7 days:

- ✅ You built a complete Habit Tracker
- ✅ You learned Python & AI-driven development
- ✅ You used Gemini CLI across a structured project
- ✅ You built analytics, recommendations, and dashboards
- ✅ You created a true portfolio project

This is **real personal development tech**!