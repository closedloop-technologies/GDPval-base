#!/bin/bash
# Setup script for creating and managing virtual environment

set -e

VENV_DIR=".venv"
PYTHON_VERSION="3.11"

echo "Setting up GDPval Base development environment..."

# Check for Python 3.11, fall back to python3
if command -v python$PYTHON_VERSION &> /dev/null; then
    PYTHON_CMD="python$PYTHON_VERSION"
elif command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
    echo "Python 3.11 not found, using $(python3 --version)"
else
    echo "No suitable Python version found. Please install Python 3.11+ first."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment with $PYTHON_CMD..."
    $PYTHON_CMD -m venv $VENV_DIR
else
    echo "Virtual environment already exists at $VENV_DIR"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source $VENV_DIR/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
if [ -f "requirements-dev.txt" ]; then
    pip install -r requirements-dev.txt
elif [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
fi

# Install package in development mode
echo "Installing package in development mode..."
pip install -e .

echo "Setup complete!"
echo "To activate the environment, run: source $VENV_DIR/bin/activate"
echo "To deactivate, run: deactivate"