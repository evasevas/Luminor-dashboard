#!/bin/bash

# Luminor Business Dashboard - Quick Start Script

echo "🚀 Starting Luminor Business Dashboard..."
echo ""

# Check if running in virtual environment
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "⚠️  No virtual environment detected."
    echo "💡 Consider creating one with: python -m venv venv && source venv/bin/activate"
    echo ""
fi

# Check if requirements are installed
if ! python -c "import streamlit" &> /dev/null; then
    echo "📦 Installing requirements..."
    pip install -r requirements.txt
    echo ""
fi

# Run Streamlit app
echo "🌐 Opening dashboard in browser..."
echo "📊 Dashboard URL: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py

