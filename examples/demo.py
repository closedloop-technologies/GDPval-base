# Example usage script for GDPval Base package

from gdpval_base import GDPvalAnalyzer
import pandas as pd
import tempfile
import os

def demo_basic_usage():
    """Demonstrate basic usage of the GDPval analyzer."""
    print("=== GDPval Base Package Demo ===")
    
    # Initialize the analyzer
    analyzer = GDPvalAnalyzer()
    print(f"Initialized GDPval Analyzer v{analyzer.get_version()}")
    
    # Create sample GDP data
    sample_data = {
        'country': ['United States', 'China', 'Japan', 'Germany', 'United Kingdom'],
        'gdp_trillions': [21.43, 14.34, 4.94, 3.85, 2.83],
        'year': [2020, 2020, 2020, 2020, 2020],
        'population_millions': [331, 1439, 126, 83, 67]
    }
    
    # Create a temporary CSV file
    df = pd.DataFrame(sample_data)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as tmp_file:
        df.to_csv(tmp_file.name, index=False)
        temp_csv_path = tmp_file.name
    
    try:
        # Load data from CSV
        print("\nLoading sample GDP data...")
        success = analyzer.load_data(temp_csv_path)
        
        if success:
            print("✓ Data loaded successfully!")
            
            # Perform analysis
            print("\nPerforming analysis...")
            results = analyzer.analyze()
            
            print(f"Total countries: {results['total_rows']}")
            print(f"Data columns: {', '.join(results['columns'])}")
            
            if results['summary_stats']:
                print("\nSummary statistics for numerical columns:")
                for col, stats in results['summary_stats'].items():
                    if 'mean' in stats:
                        print(f"  {col}: mean = {stats['mean']:.2f}")
            
            print("\nNull value counts:")
            for col, null_count in results['null_counts'].items():
                print(f"  {col}: {null_count} null values")
        else:
            print("✗ Failed to load data")
            
    finally:
        # Clean up temporary file
        if os.path.exists(temp_csv_path):
            os.unlink(temp_csv_path)

def demo_with_config():
    """Demonstrate usage with custom configuration."""
    print("\n=== Demo with Custom Configuration ===")
    
    config = {
        'analysis_mode': 'detailed',
        'include_validation': True,
        'output_format': 'verbose'
    }
    
    analyzer = GDPvalAnalyzer(config)
    print(f"Analyzer initialized with config: {analyzer.config}")

if __name__ == "__main__":
    demo_basic_usage()
    demo_with_config()
    print("\n=== Demo Complete ===")