# GDPval-base

Docker Images and analysis to partially replicate OpenAI's [GDPval](https://openai.com/index/gdpval/).

A Python package built with Python 3.11.* that uses Docker and pip + venv package managers for analyzing GDP data and performing related operations.

## Features

- **Python 3.11 Support**: Built specifically for Python 3.11.*
- **Docker Integration**: Full Docker support with development and production configurations
- **Virtual Environment Management**: Scripts for easy venv setup and management
- **Comprehensive Testing**: Test suite with pytest and coverage reporting
- **Code Quality**: Integrated linting with black, isort, flake8, and mypy
- **Modular Design**: Clean, extensible package structure

## Quick Start

### Prerequisites

- Python 3.11.*
- Docker (optional)
- Git

### Option 1: Local Development with Virtual Environment

1. **Clone the repository:**
   ```bash
   git clone https://github.com/closedloop-technologies/GDPval-base.git
   cd GDPval-base
   ```

2. **Set up the development environment:**
   ```bash
   ./scripts/setup.sh
   ```

3. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

4. **Run the package:**
   ```bash
   ./scripts/dev.sh run
   ```

### Option 2: Docker Development

1. **Clone the repository:**
   ```bash
   git clone https://github.com/closedloop-technologies/GDPval-base.git
   cd GDPval-base
   ```

2. **Build and run with Docker Compose:**
   ```bash
   # Development mode with interactive shell
   docker-compose up gdpval-base
   
   # Production mode
   docker-compose up gdpval-base-prod
   ```

3. **Or build and run with Docker directly:**
   ```bash
   docker build -t gdpval-base .
   docker run -it gdpval-base
   ```

## Usage

### Basic Usage

```python
from gdpval_base import GDPvalAnalyzer

# Initialize the analyzer
analyzer = GDPvalAnalyzer()

# Load data from a CSV file
success = analyzer.load_data("path/to/your/data.csv")

if success:
    # Perform analysis
    results = analyzer.analyze()
    print(results)
```

### With Configuration

```python
from gdpval_base import GDPvalAnalyzer

# Initialize with custom configuration
config = {
    "analysis_type": "advanced",
    "output_format": "detailed"
}
analyzer = GDPvalAnalyzer(config)

# Use the analyzer...
```

## Development

### Development Scripts

The repository includes convenient development scripts:

```bash
# Run tests with coverage
./scripts/dev.sh test

# Run linting checks
./scripts/dev.sh lint

# Format code
./scripts/dev.sh format

# Run the package
./scripts/dev.sh run
```

### Package Structure

```
GDPval-base/
├── src/
│   └── gdpval_base/
│       ├── __init__.py
│       └── core.py
├── tests/
│   ├── __init__.py
│   ├── test_core.py
│   └── test_package.py
├── scripts/
│   ├── setup.sh
│   └── dev.sh
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

### Testing

Run the test suite:

```bash
# With the development script
./scripts/dev.sh test

# Or directly with pytest
pytest tests/ -v --cov=src/gdpval_base --cov-report=html
```

### Code Quality

The project includes several code quality tools:

- **Black**: Code formatting
- **isort**: Import sorting
- **flake8**: Linting
- **mypy**: Type checking

Run all checks:

```bash
./scripts/dev.sh lint
```

Format code:

```bash
./scripts/dev.sh format
```

## Docker

### Development with Docker

```bash
# Build the image
docker build -t gdpval-base .

# Run interactively
docker run -it -v $(pwd):/app gdpval-base /bin/bash

# Run with docker-compose for development
docker-compose up gdpval-base
```

### Production Deployment

```bash
# Run in production mode
docker-compose up gdpval-base-prod

# Or with Docker directly
docker run gdpval-base
```

## Package Management

This project uses multiple package management approaches:

1. **pip + venv**: Traditional Python package management with virtual environments
2. **Docker**: Containerized dependencies and runtime environment
3. **pyproject.toml**: Modern Python packaging standards

### Installing Dependencies

```bash
# Development dependencies
pip install -r requirements-dev.txt

# Production dependencies only
pip install -r requirements.txt

# Install in editable mode
pip install -e .
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting: `./scripts/dev.sh test && ./scripts/dev.sh lint`
5. Submit a pull request

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Related Work

This project aims to partially replicate OpenAI's [GDPval](https://openai.com/index/gdpval/) functionality for GDP data analysis and validation.
