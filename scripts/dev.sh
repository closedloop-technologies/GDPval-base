#!/bin/bash
# Development script for running common tasks

set -e

VENV_DIR=".venv"

# Function to ensure virtual environment is activated
ensure_venv() {
    if [[ "$VIRTUAL_ENV" == "" ]]; then
        if [ -d "$VENV_DIR" ]; then
            echo "Activating virtual environment..."
            source $VENV_DIR/bin/activate
        else
            echo "Virtual environment not found. Run './scripts/setup.sh' first."
            exit 1
        fi
    fi
}

# Function to run tests
run_tests() {
    ensure_venv
    echo "Running tests..."
    pytest tests/ -v --cov=src/gdpval_base --cov-report=html
}

# Function to run linting
run_lint() {
    ensure_venv
    echo "Running linting..."
    echo "Running black..."
    black src/ tests/ --check --diff
    echo "Running isort..."
    isort src/ tests/ --check-only --diff
    echo "Running flake8..."
    flake8 src/ tests/
    echo "Running mypy..."
    mypy src/
}

# Function to format code
format_code() {
    ensure_venv
    echo "Formatting code..."
    black src/ tests/
    isort src/ tests/
}

# Function to run the package
run_package() {
    ensure_venv
    echo "Running GDPval Base package..."
    python -c "from gdpval_base import GDPvalAnalyzer; analyzer = GDPvalAnalyzer(); print(f'GDPval Base v{analyzer.get_version()} is ready!')"
}

# Main script logic
case "$1" in
    "test")
        run_tests
        ;;
    "lint")
        run_lint
        ;;
    "format")
        format_code
        ;;
    "run")
        run_package
        ;;
    *)
        echo "Usage: $0 {test|lint|format|run}"
        echo "  test    - Run tests with coverage"
        echo "  lint    - Run linting checks"
        echo "  format  - Format code with black and isort"
        echo "  run     - Run the package"
        exit 1
        ;;
esac