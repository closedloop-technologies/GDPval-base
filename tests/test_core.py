"""
Tests for the core GDPval functionality.
"""

import pandas as pd
import pytest

from gdpval_base.core import GDPvalAnalyzer


class TestGDPvalAnalyzer:
    """Test cases for the GDPvalAnalyzer class."""

    def test_init_default(self):
        """Test analyzer initialization with default config."""
        analyzer = GDPvalAnalyzer()
        assert analyzer.config == {}
        assert analyzer.data.empty

    def test_init_with_config(self):
        """Test analyzer initialization with custom config."""
        config = {"key": "value"}
        analyzer = GDPvalAnalyzer(config)
        assert analyzer.config == config

    def test_get_version(self):
        """Test version retrieval."""
        analyzer = GDPvalAnalyzer()
        version = analyzer.get_version()
        assert version == "0.1.0"

    def test_analyze_empty_data(self):
        """Test analysis with no data loaded."""
        analyzer = GDPvalAnalyzer()
        result = analyzer.analyze()
        assert result == {"error": "No data loaded"}

    def test_analyze_with_data(self):
        """Test analysis with sample data."""
        analyzer = GDPvalAnalyzer()
        # Create sample data
        sample_data = pd.DataFrame(
            {
                "country": ["USA", "UK", "Japan"],
                "gdp": [21.43, 2.83, 4.94],
                "year": [2020, 2020, 2020],
            }
        )
        analyzer.data = sample_data

        result = analyzer.analyze()

        assert result["total_rows"] == 3
        assert set(result["columns"]) == {"country", "gdp", "year"}
        assert "summary_stats" in result
        assert "null_counts" in result

    def test_load_data_invalid_source(self):
        """Test loading data from invalid source."""
        analyzer = GDPvalAnalyzer()
        result = analyzer.load_data("nonexistent_file.csv")
        assert result is False

    @pytest.fixture
    def sample_csv_file(self, tmp_path):
        """Create a temporary CSV file for testing."""
        csv_file = tmp_path / "sample.csv"
        data = "country,gdp,year\nUSA,21.43,2020\nUK,2.83,2020\n"
        csv_file.write_text(data)
        return str(csv_file)

    def test_load_data_local_file(self, sample_csv_file):
        """Test loading data from local CSV file."""
        analyzer = GDPvalAnalyzer()
        result = analyzer.load_data(sample_csv_file)
        assert result is True
        assert len(analyzer.data) == 2
        assert list(analyzer.data.columns) == ["country", "gdp", "year"]
