.PHONY: help setup test lint format run clean docker-build docker-run docker-dev

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Set up development environment
	@echo "Setting up development environment..."
	./scripts/setup.sh

test: ## Run tests with coverage
	@echo "Running tests..."
	./scripts/dev.sh test

lint: ## Run linting checks
	@echo "Running linting checks..."
	./scripts/dev.sh lint

format: ## Format code
	@echo "Formatting code..."
	./scripts/dev.sh format

run: ## Run the package
	@echo "Running package..."
	./scripts/dev.sh run

clean: ## Clean up generated files
	@echo "Cleaning up..."
	rm -rf .venv/
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

docker-build: ## Build Docker image
	@echo "Building Docker image..."
	docker build -t gdpval-base .

docker-run: docker-build ## Run Docker container
	@echo "Running Docker container..."
	docker run -it gdpval-base

docker-dev: ## Start development environment with Docker Compose
	@echo "Starting development environment..."
	docker-compose up gdpval-base

install: ## Install package in current environment
	@echo "Installing package..."
	pip install -e .

install-dev: ## Install package with development dependencies
	@echo "Installing package with development dependencies..."
	pip install -e .[dev]