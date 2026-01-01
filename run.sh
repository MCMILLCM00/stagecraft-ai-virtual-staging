#!/bin/bash

# StageCraft AI - Launch Script

echo "🏡 Starting StageCraft AI..."
echo "================================"

# Activate virtual environment
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import streamlit" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt --quiet
fi

# Start the application
echo "🚀 Launching Streamlit app..."
echo "================================"
streamlit run app.py

