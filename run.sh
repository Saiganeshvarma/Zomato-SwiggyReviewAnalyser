#!/bin/bash

# Quick run script for Zomato & Swiggy Review Analyzer

echo "🍽️  Starting Zomato & Swiggy Review Analyzer..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv venv"
    echo "Then run: source venv/bin/activate"
    echo "Then run: pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if Ollama server is running
echo "Checking Ollama server..."
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "⚠️  Ollama server is not running."
    echo "Please run in a separate terminal: ollama serve"
    echo ""
    read -p "Press Enter after starting Ollama server..."
fi

# Start Streamlit app
echo "🚀 Launching Streamlit app..."
echo ""
echo "The app will open in your browser at: http://localhost:8501"
echo ""
streamlit run app.py
