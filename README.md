# 🍽️ Zomato & Swiggy Review Analyzer

AI-powered sentiment analysis platform for restaurant reviews using local LLM (Llama 3.2).

## 🚀 Quick Start

### 1. Setup (First Time)
```bash
./setup.sh
```

### 2. Run Application
```bash
./run.sh
```

### 3. Access
Open browser: **http://localhost:8501**

## ✨ Features

- **Single Review Analysis** - Analyze individual reviews with AI
- **Batch Processing** - Upload CSV files, analyze multiple reviews
- **Interactive Dashboard** - 6 types of charts and visualizations
- **Category Analysis** - Food quality, delivery, packaging, pricing, service
- **Business Insights** - AI-generated recommendations
- **Export Results** - Download analysis as CSV
- **100% Local** - No cloud APIs, complete privacy

## 📋 Requirements

- Python 3.8+
- Ollama installed
- Llama 3.2 model

## 🛠️ Manual Setup

```bash
# Install Ollama
brew install ollama

# Download AI model
ollama pull llama3.2

# Start Ollama server
ollama serve

# Setup Python environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run application
streamlit run app.py
```

## 📊 Sample Usage

### Single Review
1. Navigate to "Analyze Single Review"
2. Enter review text
3. Select platform (Zomato/Swiggy)
4. Click "Analyze"

### Batch Analysis
1. Navigate to "Bulk Review Analysis"
2. Download sample CSV template
3. Upload your CSV file
4. View results and dashboard

## 📁 Project Structure

```
├── app.py                      # Main application
├── requirements.txt            # Dependencies
├── setup.sh                    # Setup script
├── run.sh                      # Run script
├── components/
│   ├── dashboard.py           # UI components
│   └── charts.py              # Visualizations
├── services/
│   ├── ollama_service.py      # AI integration
│   ├── sentiment_service.py   # Analysis logic
│   └── review_service.py      # Processing
├── utils/
│   ├── prompts.py             # AI prompts
│   └── helpers.py             # Utilities
└── data/
    └── sample_reviews.csv     # Sample data
```

For detailed explanation, see: **PROJECT_STRUCTURE_EXPLAINED.md**

## 🐛 Troubleshooting

**Ollama not connected?**
```bash
ollama serve
```

**Model not found?**
```bash
ollama pull llama3.2
```

**Module not found?**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

## 📈 Technology Stack

- **Frontend:** Streamlit
- **Backend:** Python 3.8+
- **AI Model:** Llama 3.2 (Ollama)
- **Data:** Pandas
- **Charts:** Plotly

## 🎯 CSV Format

Your CSV should have these columns:
- `review` - Review text
- `platform` - "Zomato" or "Swiggy"

Example:
```csv
review,platform
"Great food and fast delivery",Zomato
"Food was cold",Swiggy
```

## 📞 Support

- Check if Ollama is running: `ollama list`
- View Streamlit logs: `tail -f /tmp/streamlit.log`
- Restart app: `pkill -f streamlit && ./run.sh`

---

**Built with ❤️ using Python, Streamlit, Ollama & Llama 3.2**
