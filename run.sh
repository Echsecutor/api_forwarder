#!/bin/bash
# Run the API Forwarder service

set -e

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Check if config.yaml exists
if [ ! -f "config.yaml" ]; then
    echo "Error: config.yaml not found!"
    echo "Please create a config.yaml file with your target domain and settings."
    exit 1
fi

# Run the application
echo "Starting API Forwarder..."
cd src && python main.py
