#!/bin/bash

# Setup script for Zomato & Swiggy Review Analyzer
# This script sets up the entire environment and starts the application

echo "🍽️  Zomato & Swiggy Review Analyzer - Setup Script"
echo "=================================================="
echo ""

# Color codes for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Step 1: Check Python installation
echo "Step 1: Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    print_success "Python is installed: $PYTHON_VERSION"
else
    print_error "Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi
echo ""

# Step 2: Check Ollama installation
echo "Step 2: Checking Ollama installation..."
if command -v ollama &> /dev/null; then
    print_success "Ollama is installed"
else
    print_error "Ollama is not installed."
    print_info "Please install Ollama from: https://ollama.ai"
    print_info "Or run: brew install ollama (on macOS)"
    exit 1
fi
echo ""

# Step 3: Check if Ollama server is running
echo "Step 3: Checking Ollama server..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    print_success "Ollama server is running"
else
    print_info "Ollama server is not running. Starting it..."
    # Try to start Ollama in background
    ollama serve > /dev/null 2>&1 &
    sleep 3
    if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
        print_success "Ollama server started successfully"
    else
        print_error "Could not start Ollama server. Please run 'ollama serve' manually."
        exit 1
    fi
fi
echo ""

# Step 4: Check if Llama 3.2 model is available
echo "Step 4: Checking for Llama 3.2 model..."
if ollama list | grep -q "llama3.2"; then
    print_success "Llama 3.2 model is available"
else
    print_info "Llama 3.2 model not found. Pulling it now (this may take a while)..."
    ollama pull llama3.2
    if [ $? -eq 0 ]; then
        print_success "Llama 3.2 model downloaded successfully"
    else
        print_error "Failed to download Llama 3.2 model"
        exit 1
    fi
fi
echo ""

# Step 5: Create virtual environment
echo "Step 5: Setting up Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_success "Virtual environment created"
else
    print_info "Virtual environment already exists"
fi
echo ""

# Step 6: Activate virtual environment and install dependencies
echo "Step 6: Installing Python dependencies..."
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    print_success "All dependencies installed successfully"
else
    print_error "Failed to install dependencies"
    exit 1
fi
echo ""

# Step 7: Verify installation
echo "Step 7: Verifying installation..."
python3 -c "import streamlit; import ollama; import pandas; import plotly" 2>/dev/null
if [ $? -eq 0 ]; then
    print_success "All Python packages are working correctly"
else
    print_error "Some packages failed to import"
    exit 1
fi
echo ""

# Success message
echo "=================================================="
print_success "Setup completed successfully!"
echo ""
echo "To start the application, run:"
echo "  source venv/bin/activate"
echo "  streamlit run app.py"
echo ""
echo "Or simply run:"
echo "  ./run.sh"
echo ""
print_info "The application will open in your browser at http://localhost:8501"
echo "=================================================="
