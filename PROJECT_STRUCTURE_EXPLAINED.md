# 📁 Project Structure Explained

## Complete Guide to Folders and Files

This document explains the purpose and functionality of every folder and file in the Zomato & Swiggy Review Analyzer project.

---

## 📂 Root Directory

```
/Users/saiganeshpalla/Desktop/GenAi&AgenticAi/zomato&swiggy review analyser/
```

The main project folder containing all code, documentation, and resources.

---

## 📄 Core Application Files

### `app.py` (Main Application - 350+ lines)

**Purpose:** The heart of the application - main Streamlit entry point.

**What it does:**
- Initializes all services (Ollama, Sentiment, Review)
- Manages application navigation and routing
- Controls session state management
- Renders all pages (Dashboard, Single Review, Batch Analysis, Business Insights)
- Handles Ollama connection checks
- Manages user interactions and form submissions

**Key Functions:**
- `initialize_services()` - Sets up service instances
- `check_ollama_connection()` - Verifies AI server is running
- `main()` - Main application entry point
- `render_dashboard_page()` - Shows main dashboard
- `render_single_review_page()` - Single review analysis UI
- `render_bulk_analysis_page()` - Batch processing UI
- `render_business_insights_page()` - AI recommendations UI

**When to modify:** When adding new pages, changing navigation, or modifying core app behavior.

---

### `requirements.txt` (Dependencies)

**Purpose:** Lists all Python packages required to run the application.

**Contents:**
```
streamlit==1.31.0      # Web UI framework
ollama==0.1.6          # Local LLM client
pandas==2.1.4          # Data processing
plotly==5.18.0         # Interactive charts
python-dateutil==2.8.2 # Date utilities
```

**When to modify:** When adding new Python dependencies.

**How to use:**
```bash
pip install -r requirements.txt
```

---

### `setup.sh` (Automated Setup Script)

**Purpose:** One-command setup script for the entire application.

**What it does:**
- Checks Python installation
- Verifies Ollama is installed
- Starts Ollama server if needed
- Downloads llama3.2 model if missing
- Creates Python virtual environment
- Installs all dependencies
- Verifies installation

**When to use:** First time setup or when setting up on a new machine.

**How to run:**
```bash
./setup.sh
```

---

### `run.sh` (Quick Launch Script)

**Purpose:** One-command script to start the application.

**What it does:**
- Checks for virtual environment
- Activates venv
- Verifies Ollama is running
- Launches Streamlit app

**When to use:** Every time you want to start the app.

**How to run:**
```bash
./run.sh
```

---

## 📂 `/components` Folder

**Purpose:** Reusable UI components for the Streamlit interface.

### `components/dashboard.py` (220+ lines)

**Purpose:** Dashboard layouts, metric cards, and display components.

**Key Functions:**

1. **`render_metric_cards(summary)`**
   - Displays 4 metric cards (Total, Positive, Negative, Neutral)
   - Shows review counts and percentages
   
2. **`render_sentiment_charts(summary, reviews_data)`**
   - Creates pie chart for sentiment distribution
   - Shows confidence gauge
   - Displays platform comparison
   - Renders sentiment trend charts

3. **`render_category_analysis(summary)`**
   - Shows category heatmap
   - Displays category breakdown by sentiment
   
4. **`render_insights_section(summary)`**
   - Lists common complaints
   - Shows common praises
   - Displays top keywords

5. **`render_single_review_analysis(analysis)`**
   - Shows single review results
   - Displays sentiment with color coding
   - Shows detailed category breakdown

6. **`render_business_recommendations(recommendations)`**
   - Displays AI recommendations
   - Shows priority actions
   - Lists quick wins and strategies

7. **`render_welcome_dashboard()`**
   - Initial welcome screen
   - Feature list
   - Getting started guide

**When to modify:** When changing dashboard appearance or adding new UI components.

---

### `components/charts.py` (190+ lines)

**Purpose:** Plotly chart creation functions.

**Chart Functions:**

1. **`create_sentiment_pie_chart(sentiment_counts)`**
   - Creates donut/pie chart
   - Color-coded by sentiment
   - Shows percentages

2. **`create_platform_comparison_chart(platform_breakdown)`**
   - Grouped bar chart
   - Compares Zomato vs Swiggy
   - Shows sentiment by platform

3. **`create_category_heatmap(category_breakdown)`**
   - Heatmap visualization
   - Shows sentiment across categories
   - Color gradient from red to green

4. **`create_keyword_bar_chart(keywords)`**
   - Horizontal bar chart
   - Shows top 10 keywords
   - Sorted by frequency

5. **`create_confidence_gauge(average_confidence)`**
   - Gauge/speedometer chart
   - Shows average confidence score
   - Range: 0-100%

6. **`create_sentiment_trend_chart(reviews_data)`**
   - Line chart showing cumulative trends
   - Tracks sentiment over time
   - Multiple lines (Positive/Negative/Neutral)

**When to modify:** When adding new chart types or customizing visualizations.

---

## 📂 `/services` Folder

**Purpose:** Business logic layer - core functionality and AI integration.

### `services/ollama_service.py` (180+ lines)

**Purpose:** Interface with Ollama LLM for AI analysis.

**Key Methods:**

1. **`check_connection()`**
   - Verifies Ollama server is running
   - Checks if model is available
   - Returns connection status

2. **`chat(prompt, temperature)`**
   - Sends prompt to AI
   - Requests JSON formatted response
   - Returns AI response text

3. **`generate_json_response(prompt)`**
   - Gets AI response
   - Parses JSON
   - Handles errors

4. **`analyze_single_review(review_text, platform)`**
   - Analyzes one review
   - Returns structured JSON with sentiment, categories, etc.

5. **`get_batch_insights(params...)`**
   - Analyzes aggregate data
   - Finds patterns in multiple reviews

6. **`get_business_recommendations(params...)`**
   - Generates actionable recommendations
   - Priority-based suggestions

**Configuration:**
- Model: llama3.2
- Temperature: 0.3 (for consistency)
- Format: JSON (enforced)

**When to modify:** When changing AI behavior, prompts, or adding new analysis types.

---

### `services/sentiment_service.py` (120+ lines)

**Purpose:** Sentiment analysis and classification logic.

**Key Methods:**

1. **`analyze_review(review_text, platform)`**
   - Calls Ollama service
   - Returns complete analysis
   - Handles errors gracefully

2. **`get_sentiment_counts(reviews_data)`**
   - Counts Positive/Negative/Neutral
   - Returns aggregated statistics

3. **`extract_common_issues(reviews_data)`**
   - Finds recurring problems
   - From negative reviews
   - Returns list of issues

4. **`extract_common_praises(reviews_data)`**
   - Finds recurring positives
   - From positive reviews
   - Returns list of praises

5. **`get_category_sentiment_breakdown(reviews_data)`**
   - Analyzes by category
   - Food, Delivery, Packaging, etc.
   - Returns sentiment counts per category

6. **`calculate_average_confidence(reviews_data)`**
   - Computes average confidence score
   - Across all reviews

**When to modify:** When adding new sentiment categories or analysis metrics.

---

### `services/review_service.py` (190+ lines)

**Purpose:** Review processing and batch operations orchestration.

**Key Methods:**

1. **`process_single_review(review_text, platform)`**
   - Processes one review
   - Adds metadata
   - Returns complete analysis

2. **`process_batch_reviews(dataframe, progress_callback)`**
   - Processes multiple reviews
   - Shows progress updates
   - Returns list of analyses

3. **`get_analysis_summary(reviews_data)`**
   - Generates aggregate statistics
   - Calculates percentages
   - Extracts insights

4. **`_get_platform_breakdown(reviews_data)`**
   - Groups by platform
   - Counts sentiments per platform

5. **`get_reviews_dataframe(reviews_data)`**
   - Converts to exportable format
   - Creates CSV-ready structure

**When to modify:** When changing batch processing logic or adding new aggregation methods.

---

## 📂 `/utils` Folder

**Purpose:** Utility functions and helper modules.

### `utils/prompts.py` (130+ lines)

**Purpose:** AI prompt templates for different analysis types.

**Prompt Templates:**

1. **`SINGLE_REVIEW_ANALYSIS_PROMPT`**
   - Template for single review analysis
   - Defines JSON structure
   - Clear instructions for AI
   - Variables: review_text, platform

2. **`BATCH_ANALYSIS_PROMPT`**
   - Template for batch insights
   - Aggregate pattern detection
   - Variables: counts, issues, praises

3. **`BUSINESS_RECOMMENDATIONS_PROMPT`**
   - Template for recommendations
   - Priority-based actions
   - Variables: statistics, issues, praises

**Helper Functions:**

- `get_single_review_prompt()` - Formats single review prompt
- `get_batch_analysis_prompt()` - Formats batch prompt
- `get_business_recommendations_prompt()` - Formats recommendation prompt

**When to modify:** When improving AI behavior or changing output format.

---

### `utils/helpers.py` (160+ lines)

**Purpose:** Utility functions for data processing and validation.

**Key Functions:**

1. **JSON Processing:**
   - `clean_json_response()` - Removes markdown formatting
   - `parse_json_response()` - Parses with error handling

2. **Data Validation:**
   - `validate_csv_file()` - Checks CSV structure
   - `normalize_dataframe_columns()` - Standardizes column names

3. **Display Helpers:**
   - `get_sentiment_color()` - Returns color for sentiment
   - `format_percentage()` - Formats numbers as percentages
   - `truncate_text()` - Shortens long text

4. **Analysis Helpers:**
   - `extract_keywords_from_reviews()` - Finds common keywords
   - `aggregate_feedback_by_category()` - Groups by category
   - `calculate_sentiment_percentages()` - Computes percentages

5. **Sample Data:**
   - `create_sample_csv_data()` - Generates demo data

**When to modify:** When adding new utility functions or data transformations.

---

## 📂 `/data` Folder

**Purpose:** Sample data and test files.

### `data/sample_reviews.csv`

**Purpose:** Sample restaurant reviews for testing and demonstration.

**Contents:**
- 20 restaurant reviews
- Mix of Zomato and Swiggy
- Various sentiments (positive, negative, neutral)
- Different scenarios (food quality, delivery, packaging, etc.)

**Columns:**
- `review` - The review text
- `platform` - Zomato or Swiggy

**When to use:**
- Testing batch analysis
- Demonstrating features
- Learning how to format data

**How to use:**
1. Download from "Bulk Review Analysis" page
2. Upload back to test batch processing

---

## 📂 `/venv` Folder (Virtual Environment)

**Purpose:** Isolated Python environment with all dependencies.

**Contents:**
- Python interpreter
- Installed packages (streamlit, ollama, pandas, plotly)
- Package management files

**Why it exists:**
- Keeps project dependencies isolated
- Prevents conflicts with other Python projects
- Ensures consistent environment

**How to activate:**
```bash
source venv/bin/activate  # macOS/Linux
```

**When to recreate:**
- If corrupted
- When moving to new machine
- After major Python updates

---

## 📂 `/__pycache__` Folders

**Purpose:** Python bytecode cache for faster loading.

**What it contains:**
- Compiled Python files (.pyc)
- Automatically generated
- Safe to delete (will regenerate)

**You can ignore these folders** - they're created automatically.

---

## 📄 Documentation Files

### `README.md` (Complete Documentation - 350+ lines)

**Purpose:** Comprehensive project documentation.

**Sections:**
- Project overview
- Features list
- Technology stack
- Installation guide
- Usage instructions
- Project structure
- Component explanations
- Testing guide
- Troubleshooting
- Future enhancements

**When to read:** For complete understanding of the project.

---

### `START_HERE.md` (Quick Overview)

**Purpose:** First file to read - project introduction.

**Contents:**
- What you built
- Quick start (3 steps)
- Feature summary
- Documentation guide
- Quick reference

**When to read:** First time opening the project.

---

### `HOW_TO_RUN.md` (Usage Guide)

**Purpose:** Step-by-step instructions to run the application.

**Contents:**
- Current status
- 3-step guide
- Verification steps
- Testing instructions
- Troubleshooting

**When to read:** When you want to run the app.

---

### `EXECUTION_GUIDE.md` (Detailed Setup)

**Purpose:** Complete setup and execution instructions.

**Contents:**
- Quick start
- Detailed setup
- Manual setup fallback
- Testing procedures
- Sample data
- Command reference
- Troubleshooting

**When to read:** For detailed setup help or troubleshooting.

---

### `QUICKSTART.md` (Quick Reference)

**Purpose:** Fast reference guide.

**Contents:**
- Prerequisites
- Automated setup
- Manual setup
- First usage
- Test reviews
- Troubleshooting
- Commands

**When to read:** For quick command lookup.

---

### `TESTING.md` (Test Procedures - 600+ lines)

**Purpose:** Comprehensive testing guide.

**Contents:**
- 31 test cases
- 9 test categories
- Expected results
- Testing procedures
- Bug reporting

**Test Categories:**
1. Single review tests (6)
2. Batch analysis tests (5)
3. Dashboard tests (3)
4. Business insights tests (2)
5. Error handling tests (4)
6. Performance tests (3)
7. Accuracy tests (3)
8. UI/UX tests (3)
9. Export tests (2)

**When to read:** When testing features or finding bugs.

---

### `ARCHITECTURE.md` (Technical Details - 500+ lines)

**Purpose:** Deep dive into system architecture.

**Contents:**
- System overview
- Layer breakdown
- Data flow diagrams
- Design patterns
- Security considerations
- Performance optimizations
- Scalability notes
- Testing architecture

**When to read:** For understanding technical implementation.

---

### `PROJECT_SUMMARY.md` (Complete Overview - 400+ lines)

**Purpose:** Comprehensive project summary.

**Contents:**
- Completed features
- Project statistics
- Code metrics
- Technical stack
- Deliverables
- Quality checklist

**When to read:** For project overview and statistics.

---

### `STATUS.md` (Current Status)

**Purpose:** Real-time system status.

**Contents:**
- System status table
- Access URLs
- Verification results
- Running processes
- Quick actions
- Performance metrics

**When to read:** To check if everything is working.

---

### `FIXED.md` (Issue Resolution)

**Purpose:** Documents what was fixed and how.

**Contents:**
- Issues identified
- Solutions applied
- Verification tests
- Before/after comparison

**When to read:** To understand recent fixes.

---

### `FILE_STRUCTURE.txt` (Visual Structure)

**Purpose:** Visual representation of project structure.

**Contents:**
- ASCII tree diagram
- File descriptions
- Line counts
- Component breakdown

**When to read:** For quick structural overview.

---

### `PROJECT_STRUCTURE_EXPLAINED.md` (This File!)

**Purpose:** Explains every folder and file in detail.

**When to read:** To understand what each file does.

---

## 📊 Project Statistics

```
Total Files:           22 files
Python Code:           11 files (1,746 lines)
Documentation:         10 files (2,500+ lines)
Data Files:            1 file (20 reviews)
Scripts:               2 files (setup, run)

Total Size:            ~150 KB (excluding venv)
Virtual Environment:   ~500 MB
```

---

## 🎯 File Usage Guide

### For Running the App:
1. `setup.sh` - First time setup
2. `run.sh` - Start application
3. `app.py` - Main application

### For Understanding:
1. `START_HERE.md` - Begin here
2. `README.md` - Complete guide
3. `ARCHITECTURE.md` - Technical details

### For Troubleshooting:
1. `STATUS.md` - Check status
2. `HOW_TO_RUN.md` - Quick fixes
3. `EXECUTION_GUIDE.md` - Detailed help

### For Testing:
1. `TESTING.md` - Test procedures
2. `sample_reviews.csv` - Test data

### For Development:
1. `services/` - Business logic
2. `components/` - UI components
3. `utils/` - Helper functions

---

## 🔧 Modification Guide

### To Change UI:
- Modify `components/dashboard.py`
- Update `components/charts.py`
- Edit `app.py` page functions

### To Change AI Behavior:
- Edit `utils/prompts.py`
- Modify `services/ollama_service.py`
- Adjust temperature settings

### To Add Features:
- Add service methods in `services/`
- Create UI components in `components/`
- Update `app.py` routing

### To Change Analysis:
- Modify `services/sentiment_service.py`
- Update `services/review_service.py`
- Edit prompt templates

---

## 📚 Learning Path

**Beginner:**
1. Read `START_HERE.md`
2. Run `setup.sh`
3. Try the app
4. Read `README.md`

**Intermediate:**
1. Study `ARCHITECTURE.md`
2. Read code in `services/`
3. Understand `components/`
4. Review `utils/`

**Advanced:**
1. Modify prompts in `utils/prompts.py`
2. Add new chart types in `components/charts.py`
3. Extend services with new features
4. Customize AI behavior

---

## 🎓 Key Takeaways

### Core Files (Don't Delete):
- `app.py` - Main application
- `requirements.txt` - Dependencies
- `services/` folder - Core logic
- `components/` folder - UI
- `utils/` folder - Helpers

### Generated Files (Can Delete):
- `__pycache__/` - Bytecode cache
- `venv/` - Can recreate
- `/tmp/*.log` - Log files

### Configuration Files:
- `setup.sh` - Setup automation
- `run.sh` - Run automation
- `requirements.txt` - Dependencies

### Documentation (Reference):
- All `.md` files
- Read as needed
- Keep for reference

---

## 🎯 Quick Reference

```bash
# Directory Structure
├── app.py                 # Main application
├── requirements.txt       # Dependencies
├── setup.sh              # Setup script
├── run.sh                # Run script
│
├── components/           # UI components
│   ├── dashboard.py     # Dashboard layouts
│   └── charts.py        # Plotly charts
│
├── services/            # Business logic
│   ├── ollama_service.py    # AI integration
│   ├── sentiment_service.py # Sentiment analysis
│   └── review_service.py    # Review processing
│
├── utils/               # Utilities
│   ├── prompts.py      # AI prompts
│   └── helpers.py      # Helper functions
│
├── data/                # Sample data
│   └── sample_reviews.csv
│
├── venv/                # Virtual environment
│
└── *.md                 # Documentation files
```

---

**This completes the explanation of all folders and files in your project!**

**For questions about specific files, refer to this document.**

**Last Updated:** December 2, 2024
